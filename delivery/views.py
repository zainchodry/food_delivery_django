from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Delivery, DeliveryPerson
from .forms import AssignDeliveryForm
from orders.models import Order

@login_required
def delivery_list(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only staff can view deliveries.")
    deliveries = Delivery.objects.all()
    return render(request, "delivery_list.html", {"deliveries": deliveries})


@login_required
def assign_delivery(request, order_id):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only staff can assign deliveries.")

    order = get_object_or_404(Order, id=order_id)
    delivery, created = Delivery.objects.get_or_create(order=order)

    if request.method == "POST":
        form = AssignDeliveryForm(request.POST, instance=delivery)
        if form.is_valid():
            form.save()
            return redirect("delivery:delivery_list")
    else:
        form = AssignDeliveryForm(instance=delivery)

    return render(request, "assign_delivery.html", {"form": form, "order": order})


@login_required
def update_status(request, delivery_id):
    delivery = get_object_or_404(Delivery, id=delivery_id)
    if delivery.assigned_to.user != request.user:
        return HttpResponseForbidden("You are not assigned to this delivery.")

    if request.method == "POST":
        form = AssignDeliveryForm(request.POST, instance=delivery)
        if form.is_valid():
            delivery = form.save(commit=False)
            if delivery.status == "PICKED_UP":
                from django.utils import timezone
                delivery.pickup_time = timezone.now()
            elif delivery.status == "DELIVERED":
                from django.utils import timezone
                delivery.delivered_time = timezone.now()
            delivery.save()
            return redirect("delivery:my_deliveries")
    else:
        form = AssignDeliveryForm(instance=delivery)

    return render(request, "update_status.html", {"form": form, "delivery": delivery})


@login_required
def my_deliveries(request):
    try:
        delivery_person = request.user.deliveryperson
    except DeliveryPerson.DoesNotExist:
        return HttpResponseForbidden("You are not a delivery person.")
    
    deliveries = Delivery.objects.filter(assigned_to=delivery_person)
    return render(request, "my_deliveries.html", {"deliveries": deliveries})
