from django.urls import path, include

from . import views

app_name = "restaurants"

htmx_urlpatterns = [
    path(
        "<int:restaurant_pk>/menus/", views.MenuListView.as_view(), name="menu_listing"
    ),
    path("restaurants/", views.RestaurantListView.as_view(), name="restaurant_listing"),
]

urlpatterns = [
    path("", views.restaurant_index, name="restaurant_index"),
    path(
        "<int:pk>/",
        views.RestaurantDetailView.as_view(),
        name="restaurant_detail",
    ),
    path("htmx/", include(htmx_urlpatterns)),
]
