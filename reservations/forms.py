# reservations/forms.py
from datetime import date

from django import forms

from .models import TimeSlot

GUEST_CHOICES = {
    "1": "1 person",
    "2": "2 people",
    "3": "3 people",
    "4": "4 people",
    "5": "5 people",
    "6": "6 people",
    "7": "7+ people",
}


class AvailabilityQueryForm(forms.Form):
    """A form for querying table availability with reservation date, time slot,
    and party size.

    :param forms: Django's Forms.
    """

    reservation_date = forms.DateField(
        initial=date.today,
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )
    time_slot = forms.ModelChoiceField(
        queryset=TimeSlot.objects.none(),
        empty_label=None,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    party_size = forms.ChoiceField(
        choices=GUEST_CHOICES.items(),
        initial="2",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    def __init__(self, *args, restaurant_id, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["time_slot"].queryset = TimeSlot.objects.filter(
            restaurant=restaurant_id
        )
        self.fields["time_slot"].label_from_instance = lambda ts: ts.time_slot


class TableSelectionForm(AvailabilityQueryForm):
    """The form for table selection, for the specified date, time slot, and party size
    from AvailabilityQueryForm.
    """

    selected_table = forms.ModelChoiceField(
        queryset=None,  # set in __init__
        widget=forms.RadioSelect,
        error_messages={"invalid_choice": "That table is no longer available."},
    )

    def __init__(self, *args, restaurant_id, available_tables, **kwargs):
        super().__init__(*args, restaurant_id=restaurant_id, **kwargs)
        self.fields["selected_table"].queryset = available_tables

    def clean_reservation_date(self):
        value = self.cleaned_data["reservation_date"]
        if value < date.today():
            raise forms.ValidationError("Reservation date cannot be in the past.")
        return value
