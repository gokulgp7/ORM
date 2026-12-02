from django.contrib import admin

from .models import FoodOrder


@admin.register(FoodOrder)
class FoodOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_name", "food_item", "quantity", "price", "is_delivered")
    list_filter = ("is_delivered", "food_item")
    search_fields = ("customer_name", "food_item")
    list_editable = ("is_delivered",)
