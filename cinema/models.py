from django.db import models
from django.core.exceptions import ValidationError


class Hall(models.Model):
    name = models.CharField("Назва кінозалу", max_length=50)
    seats = models.PositiveIntegerField("Кількість місць")

    class Meta:
        ordering = ["name"]
        verbose_name = "кінозал"
        verbose_name_plural = "кінозали"

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField("Назва жанру", max_length=100)

    class Meta:
        ordering = ["name"]
        verbose_name = "жанр"
        verbose_name_plural = "жанри"

    def __str__(self):
        return self.name


class Screening(models.Model):
    title = models.CharField("Назва фільму", max_length=150)
    description = models.TextField("Опис", blank=True)

    genre = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
        related_name="screenings",
        verbose_name="Жанр",
    )

    hall = models.ForeignKey(
        Hall,
        on_delete=models.CASCADE,
        related_name="screenings",
        verbose_name="Кінозал",
    )

    start_time = models.DateTimeField("Час початку")
    price = models.DecimalField("Ціна квитка", max_digits=6, decimal_places=2)
    age_limit = models.PositiveIntegerField("Вікове обмеження", default=0)

    class Meta:
        ordering = ["start_time", "title"]
        verbose_name = "кіносеанс"
        verbose_name_plural = "кіносеанси"

    def clean_price(self):
        if self.price <= 0:
            raise ValidationError({"price": "Ціна повинна бути більшою за 0."})

    def clean_age_limit(self):
        if self.age_limit not in [0, 6, 12, 16, 18]:
            raise ValidationError({"age_limit": "Допустимі вікові обмеження: 0, 6, 12, 16, 18."})

    def clean(self):
        super().clean()
        self.clean_price()
        self.clean_age_limit()

    def free_seats(self):
        sold = sum(ticket.seats_count for ticket in self.tickets.all())
        return max(self.hall.seats - sold, 0)

    def __str__(self):
        return self.title


class Ticket(models.Model):
    screening = models.ForeignKey(
        Screening,
        on_delete=models.CASCADE,
        related_name="tickets",
        verbose_name="Кіносеанс",
    )

    client_name = models.CharField("Ім'я клієнта", max_length=100)
    phone = models.CharField("Номер телефону", max_length=20)
    seats_count = models.PositiveIntegerField("Кількість квитків", default=1)
    created_at = models.DateTimeField("Дата створення", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "квиток"
        verbose_name_plural = "квитки"

    def clean_phone(self):
        if not self.phone.strip():
            raise ValidationError({"phone": "Номер телефону не може бути порожнім."})

        if not self.phone.replace("+", "").replace("-", "").replace(" ", "").isdigit():
            raise ValidationError({"phone": "Введіть коректний номер телефону."})

    def clean_seats_count(self):
        if self.seats_count < 1:
            raise ValidationError({"seats_count": "Кількість квитків повинна бути не меншою за 1."})
        if hasattr(self, "screening") and self.screening_id:
            sold = sum(
                ticket.seats_count
                for ticket in self.screening.tickets.exclude(pk=self.pk)
            )
            available = max(self.screening.hall.seats - sold, 0)
            if self.seats_count > available:
                raise ValidationError(
                    {"seats_count": f"На сеансі доступно лише {available} вільних місць."}
                )

    def clean(self):
        super().clean()
        self.clean_phone()
        self.clean_seats_count()

    def __str__(self):
        return f"{self.client_name} - {self.screening.title}"