from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "model", "colorway", "price", "stock", "is_available")
    list_filter = ("model", "is_available")
    search_fields = ("name", "colorway")