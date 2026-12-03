from django.contrib import admin

from .models import Reservation, Table, TimeSlot

admin.site.register(Reservation)
admin.site.register(TimeSlot)
admin.site.register(Table)
