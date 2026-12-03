from collections.abc import Collection

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import ListView

from restaurants.models import Restaurant

from .forms import AvailabilityQueryForm, TableSelectionForm
from .models import Reservation, Table


def get_available_tables(restaurant_id: int, data: Collection):
    """A helper function to check available tables

    :param restaurant_id: The restaurant's ID
    :param data: a collection containing reservation_date, time_slot, and party_size
    :return: _description_
    """
    booked = Reservation.objects.filter(
        date=data["reservation_date"], time_slot=data["time_slot"]
    ).values("table_id")

    available_tables = Table.objects.filter(
        restaurant=restaurant_id,
        capacity__gte=int(data["party_size"]),
    ).exclude(pk__in=booked)
    return available_tables


@login_required
def reserve_restaurant(request, restaurant_id: int):
    """Loads the reserve restaurant page.

    :param request: Django's request
    :param restaurant_id: The restaurant's ID
    :return: the table selection page
    """
    form = AvailabilityQueryForm(restaurant_id=restaurant_id)
    return render(
        request,
        "reservations/reserve_restaurant.html",
        {"restaurant_id": restaurant_id, "form": form},
    )


def table_selection(request, restaurant_id: int):
    """An HTMX function for rendering the table selection component.
    The component will be rendered the once user sent availability query.

    :param request: Django's request
    :param restaurant_id: The restaurant's ID
    :return: renders the table selection component
    """
    form = AvailabilityQueryForm(request.GET, restaurant_id=restaurant_id)
    if not form.is_valid():
        return render(
            request,
            "reservations/htmx/table_selection.html",
            {
                "form_errors": form.errors,
                "restaurant_id": restaurant_id,
            },
        )

    data = form.cleaned_data
    available_tables = get_available_tables(restaurant_id, data)

    return render(
        request,
        "reservations/htmx/table_selection.html",
        {
            "available_tables": available_tables,
            "query": data,
            "restaurant_id": restaurant_id,
        },
    )


class SaveReservation(LoginRequiredMixin, View):
    """Save the reservation once the table is selected."""

    def post(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, pk=restaurant_id)

        query_form = AvailabilityQueryForm(request.POST, restaurant_id=restaurant.pk)
        if not query_form.is_valid():
            return redirect("restaurants:detail", pk=restaurant.pk)

        query = query_form.cleaned_data
        available = get_available_tables(restaurant.pk, query)

        form = TableSelectionForm(
            request.POST,
            restaurant_id=restaurant.pk,
            available_tables=available,
        )

        if form.is_valid():
            try:
                Reservation.objects.create(
                    table=form.cleaned_data["selected_table"],
                    time_slot=form.cleaned_data["time_slot"],
                    date=form.cleaned_data["reservation_date"],
                    booker=request.user,
                    customer_count=int(form.cleaned_data["party_size"]),
                )
            except IntegrityError:
                form.add_error("selected_table", "Sorry, that table was just booked.")

        return render(request, "reservations/reservation_success.html")


class ReservationListView(LoginRequiredMixin, ListView):
    """Lists all reservations made by the user currently logged in. And all
    reservations made by any user if logged in as staff.

    :param LoginRequiredMixin: A login is required to access this view.
    :param ListView: Django's list view.
    """

    model = Reservation
    paginate_by = 50
    ordering = ["-date", "-created_at"]
    template_name = "reservations/list.html"

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.is_staff:
            return qs
        return qs.filter(booker=self.request.user)
