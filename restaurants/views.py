from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import Restaurant, RestaurantCategory, MenuItem
from .forms import RestaurantForm, MenuItemForm


def restaurant_list(request):
    categories = RestaurantCategory.objects.all()
    restaurants = Restaurant.objects.all()
    return render(request, "list.html", {
        "categories": categories,
        "restaurants": restaurants,
    })


def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    menu_items = restaurant.menu_items.all()
    return render(request, "detail.html", {
        "restaurant": restaurant,
        "menu_items": menu_items
    })


@login_required
def restaurant_create(request):
    if not request.user.profile.is_restaurant_owner:
        return HttpResponseForbidden("Only restaurant owners can create restaurants.")

    if request.method == "POST":
        form = RestaurantForm(request.POST, request.FILES)
        if form.is_valid():
            restaurant = form.save(commit=False)
            restaurant.owner = request.user
            restaurant.save()
            return redirect("restaurants:list")
    else:
        form = RestaurantForm()

    return render(request, "create.html", {"form": form})


@login_required
def restaurant_edit(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.user != restaurant.owner:
        return HttpResponseForbidden("You are not allowed to edit this restaurant.")

    if request.method == "POST":
        form = RestaurantForm(request.POST, request.FILES, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect("restaurants:detail", pk=pk)
    else:
        form = RestaurantForm(instance=restaurant)

    return render(request, "edit.html", {"form": form})


@login_required
def add_menu_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if request.user != restaurant.owner:
        return HttpResponseForbidden("Only restaurant owner can add menu items.")

    if request.method == "POST":
        form = MenuItemForm(request.POST, request.FILES)
        if form.is_valid():
            menu_item = form.save(commit=False)
            menu_item.restaurant = restaurant
            menu_item.save()
            return redirect("restaurants:detail", pk=restaurant_id)
    else:
        form = MenuItemForm()

    return render(request, "menu_add.html", {
        "form": form,
        "restaurant": restaurant
    })


@login_required
def edit_menu_item(request, pk):
    menu_item = get_object_or_404(MenuItem, pk=pk)
    if request.user != menu_item.restaurant.owner:
        return HttpResponseForbidden("Only restaurant owner can edit this item.")

    if request.method == "POST":
        form = MenuItemForm(request.POST, request.FILES, instance=menu_item)
        if form.is_valid():
            form.save()
            return redirect("restaurants:detail", pk=menu_item.restaurant.id)
    else:
        form = MenuItemForm(instance=menu_item)

    return render(request, "menu_edit.html", {"form": form})
