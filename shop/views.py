from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from django.contrib.auth.decorators import user_passes_test
from django.urls import reverse_lazy
from .models import Book, Supplier, Category, Collection, Series, Publisher
from .forms import (
    BookForm, SupplierForm, CategoryForm, CollectionForm,
    SeriesForm, PublisherForm, RegistrationForm, LoginForm
)
from basket.forms import BasketAddProductForm
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import PermissionRequiredMixin


def general_view(request):
    return render(request, 'general.html')

def company_view(request):
    return render(request, 'company.html')

def contacts_view(request):
    return render(request, 'contacts.html')

def places_view(request):
    return render(request, 'places.html')




def basket_view(request):
    return render(request, 'basket.html')


# === КНИГИ ===
class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'


class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_basket'] = BasketAddProductForm()
        return context


class BookCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_book'
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list_view')


class BookUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_book'
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list_view')


class BookDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_book'
    model = Book
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('book_list_view')


# === ПОСТАВЩИКИ ===
class SupplierListView(PermissionRequiredMixin, ListView):
    permission_required = 'shop.view_supplier'
    model = Supplier
    template_name = 'suppliers/supplier_list.html'
    context_object_name = 'suppliers'


class SupplierDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shop.view_supplier'
    model = Supplier
    template_name = 'suppliers/supplier_detail.html'
    context_object_name = 'supplier'


class SupplierCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_supplier'
    model = Supplier
    form_class = SupplierForm
    template_name = 'suppliers/supplier_form.html'
    success_url = reverse_lazy('supplier_list_view')


class SupplierUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_supplier'
    model = Supplier
    form_class = SupplierForm
    template_name = 'suppliers/supplier_form.html'
    success_url = reverse_lazy('supplier_list_view')


class SupplierDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_supplier'
    model = Supplier
    template_name = 'suppliers/supplier_confirm_delete.html'
    success_url = reverse_lazy('supplier_list_view')



class SeriesListView(PermissionRequiredMixin, ListView):
    permission_required = 'shop.view_series'
    model = Series
    template_name = 'series/series_list.html'
    context_object_name = 'series_list'  


class SeriesDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shop.view_series'
    model = Series
    template_name = 'series/series_detail.html'
    context_object_name = 'series'


class SeriesCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_series'
    model = Series
    form_class = SeriesForm
    template_name = 'series/series_form.html'
    success_url = reverse_lazy('series_list_view')


class SeriesUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_series'
    model = Series
    form_class = SeriesForm
    template_name = 'series/series_form.html'
    success_url = reverse_lazy('series_list_view')


class SeriesDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_series'
    model = Series
    template_name = 'series/series_confirm_delete.html'
    success_url = reverse_lazy('series_list_view')


# === ЖАНРЫ ===
class CategoryListView(PermissionRequiredMixin, ListView):
    permission_required = 'shop.view_category'
    model = Category
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shop.view_category'
    model = Category
    template_name = 'categories/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_category'
    model = Category
    form_class = CategoryForm
    template_name = 'categories/category_form.html'
    success_url = reverse_lazy('category_list_view')


class CategoryUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_category'
    model = Category
    form_class = CategoryForm
    template_name = 'categories/category_form.html'
    success_url = reverse_lazy('category_list_view')


class CategoryDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_category'
    model = Category
    template_name = 'categories/category_confirm_delete.html'
    success_url = reverse_lazy('category_list_view')


# === ПОДБОРКИ ===
class CollectionListView(PermissionRequiredMixin, ListView):
    permission_required = 'shop.view_collection'
    model = Collection
    template_name = 'collections/collection_list.html'
    context_object_name = 'collections'


class CollectionDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shop.view_collection'
    model = Collection
    template_name = 'collections/collection_detail.html'
    context_object_name = 'collection'


class CollectionCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_collection'
    model = Collection
    form_class = CollectionForm
    template_name = 'collections/collection_form.html'
    success_url = reverse_lazy('collection_list_view')


class CollectionUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_collection'
    model = Collection
    form_class = CollectionForm
    template_name = 'collections/collection_form.html'
    success_url = reverse_lazy('collection_list_view')


class CollectionDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_collection'
    model = Collection
    template_name = 'collections/collection_confirm_delete.html'
    success_url = reverse_lazy('collection_list_view')


# === ИЗДАТЕЛЬСТВА ===
class PublisherListView(PermissionRequiredMixin, ListView):
    permission_required = 'shop.view_publisher'
    model = Publisher
    template_name = 'publishers/publisher_list.html'
    context_object_name = 'publishers'


class PublisherDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shop.view_publisher'
    model = Publisher
    template_name = 'publishers/publisher_detail.html'
    context_object_name = 'publisher'


class PublisherCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_publisher'
    model = Publisher
    form_class = PublisherForm
    template_name = 'publishers/publisher_form.html'
    success_url = reverse_lazy('publisher_list_view')


class PublisherUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_publisher'
    model = Publisher
    form_class = PublisherForm
    template_name = 'publishers/publisher_form.html'
    success_url = reverse_lazy('publisher_list_view')


class PublisherDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_publisher'
    model = Publisher
    template_name = 'publishers/publisher_confirm_delete.html'
    success_url = reverse_lazy('publisher_list_view')


# === АВТОРИЗАЦИЯ ===
def login_user(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect(request.GET.get('next') or 'book_list_view')
    else:
        form = LoginForm()
    return render(request, 'auth/login.html', {'form': form})


def registration_user(request):
    if request.method == 'POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(request.GET.get('next') or 'book_list_view')
    else:
        form = RegistrationForm()
    return render(request, 'auth/registration.html', {'form': form})


def logout_user(request):
    logout(request)
    return redirect('book_list_view')