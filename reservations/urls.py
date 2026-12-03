from django.urls import path, include

from . import views

app_name = "reservations"

htmx_urlpatterns = [
    path(
        "table_selection/<int:restaurant_id>",
        views.table_selection,
        name="table_selection",
    ),
]

urlpatterns = [
    path(
        "reserve/<int:restaurant_id>/",
        views.reserve_restaurant,
        name="select_table_page",
    ),
    path("<int:restaurant_id>/saved", views.SaveReservation.as_view(), name="saved"),
    path("htmx/", include(htmx_urlpatterns)),
    path("", views.ReservationListView.as_view(), name="reservation_list"),
]
