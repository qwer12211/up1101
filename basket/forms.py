from django import forms
from shop.models import Order


class BasketAddProductForm(forms.Form):
    """
    Форма добавления книги в корзину.
    """
    count = forms.IntegerField(
        min_value=1,
        max_value=30,
        initial=1,
        label='Количество',
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    reload = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )


class OrderForm(forms.ModelForm):
    """
    Форма оформления заказа.
    Использует новые имена полей из модели Order.
    """
    class Meta:
        model = Order
        fields = (
            'buyer_lastname',      # Фамилия
            'buyer_firstname',     # Имя
            'buyer_middlename',    # Отчество (необязательно)
            'comment',
            'delivery_address',    # Адрес доставки
            'delivery_type',
        )
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'delivery_address': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'buyer_lastname':   'Фамилия',
            'buyer_firstname':  'Имя',
            'buyer_middlename': 'Отчество',
            'comment':          'Комментарий к заказу',
            'delivery_address': 'Адрес доставки',
            'delivery_type':    'Способ доставки',
        }