from django.urls import path, include  
from .views import *
from . import views

urlpatterns = [
     


 
    path('', general_view, name='general_view'),
    path('company/', company_view, name='company_view'),
    path('company/contacts/', contacts_view, name='contacts_view'),
    path('company/places/', places_view, name='places_view'),

 
    path('books/', BookListView.as_view(), name='book_list_view'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_detail_view'),
    path('books/create/', BookCreateView.as_view(), name='book_create_view'),
    path('books/<int:pk>/update/', BookUpdateView.as_view(), name='book_update_view'),
    path('books/<int:pk>/delete/', BookDeleteView.as_view(), name='book_delete_view'),

 
    path('suppliers/', SupplierListView.as_view(), name='supplier_list_view'),
    path('suppliers/<int:pk>/', SupplierDetailView.as_view(), name='supplier_detail_view'),
    path('suppliers/create/', SupplierCreateView.as_view(), name='supplier_create_view'),
    path('suppliers/<int:pk>/update/', SupplierUpdateView.as_view(), name='supplier_update_view'),
    path('suppliers/<int:pk>/delete/', SupplierDeleteView.as_view(), name='supplier_delete_view'),


    path('series/', SeriesListView.as_view(), name='series_list_view'),
    path('series/<int:pk>/', SeriesDetailView.as_view(), name='series_detail_view'),
    path('series/create/', SeriesCreateView.as_view(), name='series_create_view'),
    path('series/<int:pk>/update/', SeriesUpdateView.as_view(), name='series_update_view'),
    path('series/<int:pk>/delete/', SeriesDeleteView.as_view(), name='series_delete_view'),


    path('categories/', CategoryListView.as_view(), name='category_list_view'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category_detail_view'),
    path('categories/create/', CategoryCreateView.as_view(), name='category_create_view'),
    path('categories/<int:pk>/update/', CategoryUpdateView.as_view(), name='category_update_view'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete_view'),


    path('collections/', CollectionListView.as_view(), name='collection_list_view'),
    path('collections/<int:pk>/', CollectionDetailView.as_view(), name='collection_detail_view'),
    path('collections/create/', CollectionCreateView.as_view(), name='collection_create_view'),
    path('collections/<int:pk>/update/', CollectionUpdateView.as_view(), name='collection_update_view'),
    path('collections/<int:pk>/delete/', CollectionDeleteView.as_view(), name='collection_delete_view'),


    path('publishers/', PublisherListView.as_view(), name='publisher_list_view'),
    path('publishers/<int:pk>/', PublisherDetailView.as_view(), name='publisher_detail_view'),
    path('publishers/create/', PublisherCreateView.as_view(), name='publisher_create_view'),
    path('publishers/<int:pk>/update/', PublisherUpdateView.as_view(), name='publisher_update_view'),
    path('publishers/<int:pk>/delete/', PublisherDeleteView.as_view(), name='publisher_delete_view'),

    path('login/', login_user, name='login_user'),
    path('registration/', registration_user, name='registration_user'),
    path('logout/', logout_user, name='logout_user'),

    path('basket/', include('basket.urls')), 
]