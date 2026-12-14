from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .decorators import staff_required
from .forms import GenreForm, HallForm, ScreeningForm, TicketForm
from .models import Genre, Hall, Screening, Ticket


def home(request):
    screenings = Screening.objects.select_related("genre", "hall").order_by("start_time")[:3]
    return render(request, "cinema/main.html", {"screenings": screenings})


def screening_list(request):
    screenings = Screening.objects.select_related("genre", "hall")
    query = request.GET.get("q", "").strip()
    genre_id = request.GET.get("genre")

    if query:
        screenings = screenings.filter(title__icontains=query)
    if genre_id:
        screenings = screenings.filter(genre_id=genre_id)

    genres = Genre.objects.all()
    return render(
        request,
        "cinema/screening_list.html",
        {"screenings": screenings, "genres": genres, "query": query, "genre_id": genre_id},
    )


def screening_detail(request, screening_id):
    screening = get_object_or_404( Screening.objects.select_related("genre", "hall"), pk=screening_id)
    return render(request, "cinema/screening_detail.html", {"screening": screening})


def genre_list(request):
    genres = Genre.objects.prefetch_related("screenings")
    return render(request, "cinema/genrePage.html", {"genres": genres})


@staff_required
def genre_create(request):
    form = GenreForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Genre created.")
        return redirect("cinema:genre_list")
    return render(request, "cinema/genre_create.html", {"form": form})


@staff_required
def genre_update(request, genre_id):
    genre = get_object_or_404(Genre, pk=genre_id)
    form = GenreForm(request.POST or None, instance=genre)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Genre updated.")
        return redirect("cinema:genre_list")
    
    return render(request, "cinema/genre_update.html", {"form": form, "genre": genre})


@staff_required
def genre_delete(request, genre_id):
    genre = get_object_or_404(Genre, pk=genre_id)
    if request.method == "POST":
        genre.delete()
        messages.success(request, "Genre deleted.")
        return redirect("cinema:genre_list")
    
    return render(request, "cinema/genre_delete.html", {"genre": genre})


@staff_required
def screening_create(request):
    form = ScreeningForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        screening = form.save()
        messages.success(request, "Screening created.")
        return redirect("cinema:screening_detail", screening_id=screening.pk)
    
    return render(request, "cinema/screening_create.html", {"form": form})


@staff_required
def screening_update(request, screening_id):
    screening = get_object_or_404(Screening, pk=screening_id)
    form = ScreeningForm(request.POST or None, instance=screening)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Screening updated.")
        return redirect("cinema:screening_detail", screening_id=screening.pk)
    return render(
        request, "cinema/screening_update.html", {"form": form, "screening": screening}
    )


@staff_required
def screening_delete(request, screening_id):
    screening = get_object_or_404(Screening, pk=screening_id)
    if request.method == "POST":
        screening.delete()
        messages.success(request, "Screening deleted.")
        return redirect("cinema:screening_list")
    
    return render( request, "cinema/screening_delete.html", {"screening": screening})


def hall_list(request):
    halls = Hall.objects.all()
    return render(request, "cinema/hall_list.html", {"halls": halls})


def hall_detail(request, hall_id):
    hall = get_object_or_404(Hall, pk=hall_id)
    hall_screenings = hall.screenings.select_related("genre").order_by("start_time")
    return render(
        request, "cinema/hall_detail.html", {"hall": hall, "hall_screenings": hall_screenings})


@staff_required
def hall_create(request):
    form = HallForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        hall = form.save()
        messages.success(request, "Hall created.")
        return redirect("cinema:hall_detail", hall_id=hall.pk)
    return render(request, "cinema/hall_create.html", {"form": form})


@staff_required
def hall_update(request, hall_id):
    hall = get_object_or_404(Hall, pk=hall_id)
    form = HallForm(request.POST or None, instance=hall)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Hall updated.")
        return redirect("cinema:hall_detail", hall_id=hall.pk)
    return render(
        request, "cinema/hall_update.html", {"form": form, "hall": hall} )


@staff_required
def hall_delete(request, hall_id):
    hall = get_object_or_404(Hall, pk=hall_id)
    if request.method == "POST":
        hall.delete()
        messages.success(request, "Hall deleted.")
        return redirect("cinema:hall_list")
    return render(request, "cinema/hall_delete.html", {"hall": hall})


@staff_required
def ticket_list(request):
    tickets = Ticket.objects.select_related("screening")
    return render(request, "cinema/ticket_list.html", {"tickets": tickets})


def ticket_create(request):
    form = TicketForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        ticket = form.save()
        messages.success(request, "Ticket created.")
        return redirect("cinema:ticket_list")
    return render(request, "cinema/ticket_create.html", {"form": form})


@staff_required
def ticket_update(request, ticket_id):
    ticket = get_object_or_404(Ticket, pk=ticket_id)
    form = TicketForm(request.POST or None, instance=ticket)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Ticket updated.")
        return redirect("cinema:ticket_list")
    return render( request, "cinema/ticket_update.html",  {"form": form, "ticket": ticket})


@staff_required
def ticket_delete(request, ticket_id):
    ticket = get_object_or_404(Ticket, pk=ticket_id)
    if request.method == "POST":
        ticket.delete()
        messages.success(request, "Ticket deleted.")
        return redirect("cinema:ticket_list")
    return render(request, "cinema/ticket_delete.html", {"ticket": ticket})
