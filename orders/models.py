from django.db import models
from django.contrib.auth.models import User
from restaurants.models import MenuItem
from cart.models import Cart

ORDER_STATUS = [
    ("PENDING", "Pending"),
    ("PREPARING", "Preparing"),
    ("ON_THE_WAY", "On The Way"),
    ("DELIVERED", "Delivered"),
    ("CANCELLED", "Cancelled"),
]

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.TextField()
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.item.name}"
