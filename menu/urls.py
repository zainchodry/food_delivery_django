from django.urls import path
from . import views

app_name = "menu"

urlpatterns = [
    path("restaurant/<int:restaurant_id>/", views.menu_items_by_restaurant, name="menu_items_by_restaurant"),
    path("item/<int:id>/", views.item_detail, name="item_detail"),

    path("restaurant/<int:restaurant_id>/add/", views.add_food_item, name="add_food_item"),
    path("item/<int:id>/edit/", views.edit_food_item, name="edit_food_item"),
]
