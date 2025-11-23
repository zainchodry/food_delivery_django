from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart, CartItem
from restaurants.models import MenuItem
from django.contrib.auth.decorators import login_required

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, "cart.html", {"cart": cart})

@login_required
def add_to_cart(request, item_id):
    cart, created = Cart.objects.get_or_create(user=request.user)
    item = get_object_or_404(MenuItem, id=item_id)

    cart_item, created = CartItem.objects.get_or_create(cart=cart, item=item)

    if not created:
        cart_item.quantity += 1

    cart_item.save()
    return redirect("cart:cart_view")

@login_required
def remove_from_cart(request, item_id):
    cart = get_object_or_404(Cart, user=request.user)
    item = get_object_or_404(MenuItem, id=item_id)

    CartItem.objects.filter(cart=cart, item=item).delete()
    return redirect("cart:cart_view")

@login_required
def update_quantity(request, item_id):
    cart = get_object_or_404(Cart, user=request.user)
    item = get_object_or_404(MenuItem, id=item_id)
    cart_item = get_object_or_404(CartItem, cart=cart, item=item)

    qty = int(request.POST.get("quantity", 1))
    cart_item.quantity = qty
    cart_item.save()

    return redirect("cart:cart_view")
