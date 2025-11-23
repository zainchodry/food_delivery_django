from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from cart.models import Cart, CartItem
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)

    if request.method == "POST":
        address = request.POST.get("address")

        order = Order.objects.create(
            user=request.user,
            total_amount=cart.total_price(),
            address=address
        )

        for cart_item in cart.cartitem_set.all():
            OrderItem.objects.create(
                order=order,
                item=cart_item.item,
                quantity=cart_item.quantity,
                price=cart_item.item.price
            )

        cart.cartitem_set.all().delete()

        return redirect("orders:order_success", order.id)

    return render(request, "checkout.html", {"cart": cart})


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "order_success.html", {"order": order})


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "order_list.html", {"orders": orders})
