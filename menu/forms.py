from django import forms
from .models import FoodItem

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ["category", "name", "description", "price", "image", "is_available"]
        widgets = {
            "category": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter food category (e.g., Pizza, Burger)"
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter food item name"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Enter description",
                "rows": 3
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
