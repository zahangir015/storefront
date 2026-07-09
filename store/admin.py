from django.contrib import admin

# Register your models here.
from .models import (
    Promotion,
    Collection,
    Product,
    Customer,
    Address,
    Order,
    OrderItem,
    Cart,
    CartItem,
)


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ('description', 'discount', 'start_date', 'end_date')
    search_fields = ('description',)
    ordering = ('start_date',)


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'featured_product')
    search_fields = ('title',)
    ordering = ('title',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'unit_price', 'inventory', 'collection', 'like_count', 'tag_labels', 'created_at')
    search_fields = ('title', 'slug', 'description')
    list_filter = ('collection',)
    ordering = ('title',)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'email',
        'phone_number',
        'membership',
        'like_count',
        'tag_labels',
        'created_at',
    )
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('membership',)
    ordering = ('last_name', 'first_name')


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('customer', 'street', 'city', 'state', 'postal_code', 'country')
    search_fields = ('customer__first_name', 'customer__last_name', 'city', 'postal_code', 'country')
    ordering = ('customer__last_name', 'customer__first_name')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'payment_status', 'total_amount', 'order_date', 'shipped_date')
    search_fields = ('customer__first_name', 'customer__last_name', 'customer__email', 'status')
    list_filter = ('status', 'payment_status')
    ordering = ('-order_date',)


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'unit_price')
    search_fields = ('product__title', 'order__id')
    ordering = ('order',)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'updated_at')
    ordering = ('-created_at',)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity')
    search_fields = ('product__title',)
    ordering = ('cart',)
