from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BookViewSet, OrderViewSet, OrderItemViewSet,
    CategoryViewSet, CollectionViewSet, SeriesViewSet,
    PublisherViewSet, SupplierViewSet
)

router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')           
router.register(r'order-items', OrderItemViewSet, basename='orderitem')  
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'collections', CollectionViewSet, basename='collection')
router.register(r'series', SeriesViewSet, basename='series')      
router.register(r'publishers', PublisherViewSet, basename='publisher')  
router.register(r'suppliers', SupplierViewSet, basename='supplier')

urlpatterns = [
    path('', include(router.urls)),  
]