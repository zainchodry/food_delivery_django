from django.urls import path
from . import views

app_name = "restaurants"

urlpatterns = [
    path("", views.restaurant_list, name="list"),
    path("<int:pk>/", views.restaurant_detail, name="detail"),
    path("create/", views.restaurant_create, name="create"),
    path("<int:pk>/edit/", views.restaurant_edit, name="edit"),

    # Menu items
    path("<int:restaurant_id>/menu/add/", views.add_menu_item, name="menu_add"),
    path("menu/<int:pk>/edit/", views.edit_menu_item, name="menu_edit"),
]
