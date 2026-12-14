from django.contrib import admin

from .models import Genre, Hall, Screening, Ticket


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ("name", "seats")
    search_fields = ("name",)
    list_filter = ("seats",)


@admin.register(Screening)
class ScreeningAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "hall", "start_time", "price")
    list_filter = ("genre", "hall", "age_limit")
    search_fields = ("title", "description")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("client_name", "screening", "seats_count", "phone", "created_at")
    list_filter = ("screening",)
    search_fields = ("client_name", "phone")
