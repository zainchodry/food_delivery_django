from django import forms
from .models import Delivery

class AssignDeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ["assigned_to", "status"]
