from django.contrib import admin
from .models import Order, OrderStatus, PickupPoint


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'product', 'quantity', 'status', 'pickup_point', 'created_at')
    list_filter = ('status', 'pickup_point', 'created_at')
    search_fields = ('client__username', 'product__name')


@admin.register(OrderStatus)
class OrderStatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(PickupPoint)
class PickupPointAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'address')
