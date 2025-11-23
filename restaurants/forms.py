from django import forms
from .models import Restaurant, MenuItem

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = [
            "name",
            "category",
            "address",
            "description",
            "open_time",
            "close_time",
            "logo",
        ]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter restaurant name"
            }),
            "category": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter category (e.g., Italian, Fast Food)"
            }),
            "address": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter address"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Enter restaurant description",
                "rows": 3
            }),
            "open_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time"
            }),
            "close_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time"
            }),
            "logo": forms.FileInput(attrs={
                "class": "form-control"
            }),
        }


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ["name", "description", "price", "image", "is_available"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter menu item name"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Enter item description",
                "rows": 2
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter price"
            }),
            "image": forms.FileInput(attrs={
                "class": "form-control"
            }),
            "is_available": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }
