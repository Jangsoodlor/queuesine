from django.views.generic import DetailView, ListView
from .models import Restaurant, Menu
from django.shortcuts import render


def restaurant_index(request):
    return render(request, "restaurants/index.html")


class RestaurantDetailView(DetailView):
    model = Restaurant
    template_name = "restaurants/detail.html"


class MenuListView(ListView):
    model = Menu
    template_name = "restaurants/htmx/menu_listing.html"
    context_object_name = "menus"
    paginate_by = 12
    ordering = ["name"]

    def get_queryset(self):
        return Menu.objects.filter(restaurant_id=self.kwargs.get("restaurant_pk"))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["restaurant_pk"] = self.kwargs["restaurant_pk"]
        return ctx


class RestaurantListView(ListView):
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
