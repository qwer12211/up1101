from django.contrib import admin
from .models import (
    Category, Collection, Series, Publisher, Supplier,
    Book, Order, OrderItem
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin): pass

@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin): pass

@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin): pass

@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin): pass

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin): pass

@admin.register(Book)
class BookAdmin(admin.ModelAdmin): pass

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): pass

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin): pass