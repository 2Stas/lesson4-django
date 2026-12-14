from django.urls import path

from . import views

app_name = "cinema"

urlpatterns = [
    path("", views.home, name="home"),
    path("screenings/", views.screening_list, name="screening_list"),
    path("screenings/add/", views.screening_create, name="screening_create"),
    path(
        "screenings/<int:screening_id>/",
        views.screening_detail,
        name="screening_detail",
    ),
    path(
        "screenings/<int:screening_id>/edit/",
        views.screening_update,
        name="screening_update",
    ),
    path(
        "screenings/<int:screening_id>/delete/",
        views.screening_delete,
        name="screening_delete",
    ),
    path("halls/", views.hall_list, name="hall_list"),
    path("halls/add/", views.hall_create, name="hall_create"),
    path("halls/<int:hall_id>/", views.hall_detail, name="hall_detail"),
    path("halls/<int:hall_id>/edit/", views.hall_update, name="hall_update"),
    path("halls/<int:hall_id>/delete/", views.hall_delete, name="hall_delete"),
    path("genres/", views.genre_list, name="genre_list"),
    path("genres/add/", views.genre_create, name="genre_create"),
    path("genres/<int:genre_id>/edit/", views.genre_update, name="genre_update"),
    path("genres/<int:genre_id>/delete/", views.genre_delete, name="genre_delete"),
    path("tickets/", views.ticket_list, name="ticket_list"),
    path("tickets/add/", views.ticket_create, name="ticket_create"),
    path("tickets/<int:ticket_id>/edit/", views.ticket_update, name="ticket_update"),
    path("tickets/<int:ticket_id>/delete/", views.ticket_delete, name="ticket_delete"),
]
