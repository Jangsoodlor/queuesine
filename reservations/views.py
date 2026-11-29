from django.shortcuts import render
from .models import Table, Reservation
from .forms import AvailabilityQueryForm
from django.contrib.auth.decorators import login_required


@login_required
def select_table_page(request, restaurant_id: int):
    form = AvailabilityQueryForm(restaurant_id=restaurant_id)
    return render(
        request,
        "reservations/select_table.html",
        {"restaurant_id": restaurant_id, "form": form},
    )


def table_selection(request, restaurant_id: int):
    form = AvailabilityQueryForm(request.GET, restaurant_id=restaurant_id)
    if not form.is_valid():
        return render(
            request,
            "reservations/htmx/table_selection.html",
            {"form_errors": form.errors},
        )

    data = form.cleaned_data
    booked = Reservation.objects.filter(
        date=data["reservation_date"], time_slot=data["time_slot"]
    ).values("table_id")

    available_tables = Table.objects.filter(
        restaurant=restaurant_id,
        capacity__gte=int(data["party_size"]),
    ).exclude(pk__in=booked)

    return render(
        request,
        "reservations/htmx/table_selection.html",
        {
            "available_tables": available_tables,
            "query": data,
        },
    )


def save_reservation(request):
    return render(request, "reservations/table_booked.html")
