from django.views.generic import DetailView, ListView
from .models import Restaurant, Menu
from django.shortcuts import render


def restaurant_index(request):
    """Loads a bare restaurant index page. The restaurant themselves are loaded by
    RestaurantListView.

    :param request: Django's request
    :return: renders index.html
    """
    return render(request, "restaurants/index.html")


class RestaurantDetailView(DetailView):
    """Show the detail view of the restaurants.
    The menus are loaded by MenuListView

    :param DetailView: Django's detail view.
    """

    model = Restaurant
    template_name = "restaurants/detail.html"


class MenuListView(ListView):
    """An HTMX view that Lists all menus of a restaurant

    :param ListView: Django's list view
    """

    model = Menu
    template_name = "restaurants/htmx/menu_listing.html"
    context_object_name = "menus"
    paginate_by = 12
    ordering = ["name"]

    def get_queryset(self):
        """Get menu belonging to a certain restaurant.

        :return: All menu belonging to a certain restaurant.
        """
        return super().get_queryset().filter(restaurant_id=self.kwargs["restaurant_pk"])

    def get_context_data(self, **kwargs):
        """Add Restaurant's private key as a context data

        :return: context data with restaurant_pk
        """
        ctx = super().get_context_data(**kwargs)
        ctx["restaurant_pk"] = self.kwargs["restaurant_pk"]
        return ctx


class RestaurantListView(ListView):
    """An HTMX view that lists all restaurants

    :param ListView: Django's list view.
    """

    model = Restaurant
    template_name = "restaurants/htmx/restaurant_listing.html"
    context_object_name = "restaurants"
    paginate_by = 12
    ordering = ["name"]

    def get_queryset(self):
        search = self.request.GET.get("restaurant_search", "").strip()
        if not search:
            return super().get_queryset()
        return super().get_queryset().filter(name__icontains=search)
