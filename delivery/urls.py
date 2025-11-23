from django.urls import path
from . import views

app_name = "delivery"

urlpatterns = [
    path("", views.delivery_list, name="delivery_list"),
    path("assign/<int:order_id>/", views.assign_delivery, name="assign_delivery"),
    path("my/", views.my_deliveries, name="my_deliveries"),
    path("update/<int:delivery_id>/", views.update_status, name="update_status"),
]
