from django.db import models
from django.contrib.auth.models import User


class RestaurantCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="restaurants")
    name = models.CharField(max_length=255)
    category = models.ForeignKey(RestaurantCategory, on_delete=models.SET_NULL, null=True)
    address = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    open_time = models.TimeField()
    close_time = models.TimeField()
    logo = models.ImageField(upload_to="restaurant_logos/", blank=True, null=True)

    def __str__(self):
        return self.name

    def is_open(self):
        from datetime import datetime
        now = datetime.now().time()
        return self.open_time <= now <= self.close_time


class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name="menu_items")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="menu_items/", blank=True, null=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"
