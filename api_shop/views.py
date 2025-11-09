from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .serializers import (
    CategorySerializer, CollectionSerializer, SeriesSerializer,
    PublisherSerializer, SupplierSerializer, BookSerializer,
    OrderSerializer, OrderItemSerializer
)
from shop.models import (
    Category, Collection, Series, Publisher, Supplier,
    Book, Order, OrderItem
)
from .permission import CustomPermission  # Оставляем, если есть


class PaginationPage(PageNumberPagination):
    page_size = 10


# ========== КНИГИ (было Items) ==========
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Book.objects.all()
        title = self.request.query_params.get('title', None)
        description = self.request.query_params.get('description', None)

        if title is not None:
            queryset = queryset.filter(title__icontains=title)
        if description is not None:
            queryset = queryset.filter(description__icontains=description)
        return queryset


# ========== ЗАКАЗЫ ==========
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Order.objects.all()
        buyer_firstname = self.request.query_params.get('buyer_firstname', None)
        buyer_lastname = self.request.query_params.get('buyer_lastname', None)

        if buyer_firstname is not None:
            queryset = queryset.filter(buyer_firstname__icontains=buyer_firstname)
        if buyer_lastname is not None:
            queryset = queryset.filter(buyer_lastname__icontains=buyer_lastname)
        return queryset


# ========== ПОЗИЦИИ ЗАКАЗА (было Pos_order) ==========
class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = OrderItem.objects.all()
        book_id = self.request.query_params.get('book', None)
        order_id = self.request.query_params.get('order', None)

        if book_id is not None:
            queryset = queryset.filter(book__id=book_id)
        if order_id is not None:
            queryset = queryset.filter(order__id=order_id)
        return queryset


# ========== КАТЕГОРИИ ==========
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Category.objects.all()
        name = self.request.query_params.get('name', None)
        description = self.request.query_params.get('description', None)

        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        if description is not None:
            queryset = queryset.filter(description__icontains=description)
        return queryset


# ========== КОЛЛЕКЦИИ ==========
class CollectionViewSet(viewsets.ModelViewSet):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Collection.objects.all()
        name = self.request.query_params.get('name', None)
        description = self.request.query_params.get('description', None)

        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        if description is not None:
            queryset = queryset.filter(description__icontains=description)
        return queryset


# ========== СЕРИИ (было Brand) ==========
class SeriesViewSet(viewsets.ModelViewSet):
    queryset = Series.objects.all()
    serializer_class = SeriesSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Series.objects.all()
        name = self.request.query_params.get('name', None)

        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        return queryset


# ========== ИЗДАТЕЛЬСТВА (было Factory) ==========
class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Publisher.objects.all()
        name = self.request.query_params.get('name', None)
        country = self.request.query_params.get('country', None)

        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        if country is not None:
            queryset = queryset.filter(country__icontains=country)
        return queryset


# ========== ПОСТАВЩИКИ ==========
class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [CustomPermission]
    pagination_class = PaginationPage

    def get_queryset(self):
        queryset = Supplier.objects.all()
        name = self.request.query_params.get('name', None)
        contact_info = self.request.query_params.get('contact_info', None)

        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        if contact_info is not None:
            queryset = queryset.filter(contact_info__icontains=contact_info)
        return queryset