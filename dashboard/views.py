from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from restaurants.models import Restaurant
from orders.models import Order
from delivery.models import Delivery
from menu.models import FoodItem
from django.contrib.auth.models import User

@login_required
def dashboard_home(request):
    user = request.user
    context = {}

    if user.is_staff:
        context['total_users'] = User.objects.count()
        context['total_restaurants'] = Restaurant.objects.count()
        context['total_orders'] = Order.objects.count()
        context['pending_deliveries'] = Delivery.objects.filter(status="PENDING").count()
        return render(request, "admin_dashboard.html", context)

    elif hasattr(user, "profile") and user.profile.is_restaurant_owner:
        restaurants = Restaurant.objects.filter(owner=user)
        orders = Order.objects.filter(items__item__restaurant__in=restaurants).distinct()
        menu_items = FoodItem.objects.filter(restaurant__in=restaurants)
        context['restaurants'] = restaurants
        context['orders'] = orders
        context['menu_items'] = menu_items
        return render(request, "owner_dashboard.html", context)

    elif hasattr(user, "deliveryperson"):
        deliveries = Delivery.objects.filter(assigned_to=user.deliveryperson)
        context['deliveries'] = deliveries
        return render(request, "delivery_dashboard.html", context)

    else:
        orders = Order.objects.filter(user=user)
        context['orders'] = orders
        return render(request, "customer_dashboard.html", context)
