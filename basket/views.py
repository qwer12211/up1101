# basket/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from basket.forms import BasketAddProductForm, OrderForm
from .basket import Basket
from shop.models import Book, Order, OrderItem


def basket_detail(request):
    basket = Basket(request)
    return render(request, 'basket/basket_detail.html', {'basket': basket})


def basket_remove(request, book_id):
    basket = Basket(request)
    book = get_object_or_404(Book, pk=book_id)
    basket.remove(book)
    return redirect('basket_detail')


def basket_clear(request):
    basket = Basket(request)
    basket.clear()
    return redirect('basket_detail')


@require_POST
def basket_add(request, book_id):
    basket = Basket(request)
    book = get_object_or_404(Book, pk=book_id)
    form = BasketAddProductForm(request.POST)
    if form.is_valid():
        basket.add(
            book=book,
            count=form.cleaned_data['count'],
            update_count=form.cleaned_data['reload']
        )
    return redirect('basket_detail')


@login_required
# @permission_required('shop.add_orderitem') \
def basket_buy(request):
    basket = Basket(request)
    if len(basket) <= 0:
        return redirect('basket_detail')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                buyer_lastname=form.cleaned_data['buyer_lastname'],
                buyer_firstname=form.cleaned_data['buyer_firstname'],
                buyer_middlename=form.cleaned_data['buyer_middlename'],
                comment=form.cleaned_data['comment'],
                delivery_address=form.cleaned_data['delivery_address'],
                delivery_type=form.cleaned_data['delivery_type']
            )

            for item in basket:
                OrderItem.objects.create(
                    order=order,
                    book=item['book'],
                    quantity=item['count'],  
                    discount=0
                )

            basket.clear()
            return render(request, 'basket/order_created.html', {'order': order})
    else:
        form = OrderForm()

    return render(request, 'basket/order_form.html', {'form_order': form, 'basket': basket})