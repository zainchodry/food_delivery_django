from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import FoodItem, FoodCategory
from restaurants.models import Restaurant
from .forms import FoodItemForm


def menu_items_by_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    items = FoodItem.objects.filter(restaurant=restaurant)

    categories = FoodCategory.objects.all()
    category_filter = request.GET.get("category")
    if category_filter:
        items = items.filter(category__name__icontains=category_filter)

    return render(request, "item_list.html", {
        "restaurant": restaurant,
        "items": items,
        "categories": categories
    })


def item_detail(request, id):
    item = get_object_or_404(FoodItem, id=id)
    return render(request, "item_detail.html", {
        "item": item
    })


@login_required
def add_food_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if request.user != restaurant.owner:
        return HttpResponseForbidden("You cannot add items to this restaurant.")

    if request.method == "POST":
        form = FoodItemForm(request.POST, request.FILES)
        if form.is_valid():
            food_item = form.save(commit=False)
            food_item.restaurant = restaurant
            food_item.save()
            return redirect("menu:menu_items_by_restaurant", restaurant_id=restaurant.id)
    else:
        form = FoodItemForm()

    return render(request, "add_food_item.html", {"form": form, "restaurant": restaurant})


@login_required
def edit_food_item(request, id):
    food_item = get_object_or_404(FoodItem, id=id)
    if request.user != food_item.restaurant.owner:
        return HttpResponseForbidden("You cannot edit this item.")

    if request.method == "POST":
        form = FoodItemForm(request.POST, request.FILES, instance=food_item)
        if form.is_valid():
            form.save()
            return redirect("menu:menu_items_by_restaurant", restaurant_id=food_item.restaurant.id)
    else:
        form = FoodItemForm(instance=food_item)

    return render(request, "edit_food_item.html", {"form": form, "food_item": food_item})
