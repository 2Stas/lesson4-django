from django import forms
from django.core.exceptions import ValidationError

from .models import Genre, Hall, Screening, Ticket


class HallForm(forms.ModelForm):
    class Meta:
        model = Hall
        fields = ["name", "seats"]


class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ["name"]


class ScreeningForm(forms.ModelForm):
    class Meta:
        model = Screening
        fields = [
            "title",
            "description",
            "genre",
            "hall",
            "start_time",
            "price",
            "age_limit",
        ]
        widgets = {
            "start_time": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["start_time"].input_formats = ["%Y-%m-%dT%H:%M"]


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["screening", "client_name", "phone", "seats_count"]

    def clean_seats_count(self):
        seats_count = self.cleaned_data["seats_count"]
        if seats_count < 1:
            raise ValidationError("The number of tickets must be at least 1.")

        screening = self.cleaned_data.get("screening")
        if screening is not None:
            sold = sum(
                ticket.seats_count
                for ticket in screening.tickets.exclude(pk=self.instance.pk)
            )
            available = max(screening.hall.seats - sold, 0)
            if seats_count > available:
                raise ValidationError(
                    f"Only {available} seats are available for this screening."
                )
        return seats_count
