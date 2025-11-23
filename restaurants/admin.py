from django.contrib import admin
from .models import RestaurantCategory, Restaurant, MenuItem

admin.site.register(RestaurantCategory)
admin.site.register(Restaurant)
admin.site.register(MenuItem)
