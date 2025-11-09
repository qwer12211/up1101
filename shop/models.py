from django.db import models
from django.utils import timezone

MAX_LENGTH = 255

class Category(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Жанр')
    description = models.TextField(null=True, blank=True, verbose_name='Описание жанра')

    def __str__(self):
        return self.name    
    
    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


class Collection(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Название подборки')
    description = models.TextField(null=True, blank=True, verbose_name='Описание подборки')

    def __str__(self):
        return self.name    
    
    class Meta:
        verbose_name = 'Подборка'
        verbose_name_plural = 'Подборки'


class Series(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Название серии')
    description = models.TextField(null=True, blank=True, verbose_name='Описание серии')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Серия'
        verbose_name_plural = 'Серии'


class Publisher(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Издательство')
    country = models.CharField(max_length=MAX_LENGTH, null=True, blank=True, verbose_name='Страна')
    website = models.URLField(null=True, blank=True, verbose_name='Сайт издательства')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Издательство'
        verbose_name_plural = 'Издательства'


class Supplier(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Поставщик')
    contact_info = models.TextField(null=True, blank=True, verbose_name='Контактная информация')
    photo = models.ImageField(upload_to='books/suppliers/%Y/%m/%d', null=True, blank=True, verbose_name='Логотип')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'


class Book(models.Model):
    title = models.CharField(max_length=MAX_LENGTH, verbose_name='Название книги')
    author = models.CharField(max_length=MAX_LENGTH, verbose_name='Автор')
    description = models.TextField(null=True, blank=True, verbose_name='Аннотация')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    cover = models.ImageField(upload_to='books/covers/%Y/%m/%d', null=True, blank=True, verbose_name='Обложка')
    pages = models.PositiveIntegerField(null=True, blank=True, verbose_name='Кол-во страниц')
    isbn = models.CharField(max_length=13, null=True, blank=True, verbose_name='ISBN')
    publish_year = models.PositiveIntegerField(null=True, blank=True, verbose_name='Год издания')
    create_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    is_available = models.BooleanField(default=True, verbose_name='В наличии')

    
    genre = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='Жанр')
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Подборка')
    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Издательство')
    series = models.ForeignKey(Series, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Серия')
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Поставщик')

    def __str__(self):
        return f"{self.title} — {self.author} ({self.price} ₽)"
    
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['-create_date']


class Order(models.Model):
    SHOP = "EzkhereShop"
    COURIER = "KrutoiChel"
    PICKUPPOINT = "PP"
    TYPE_DELIVERY = [
        (SHOP, 'Самовывоз из магазина'),
        (COURIER, 'Курьерская доставка'),
        (PICKUPPOINT, 'Пункт выдачи'),
    ]

    buyer_lastname = models.CharField(max_length=MAX_LENGTH, verbose_name='Фамилия покупателя')
    buyer_firstname = models.CharField(max_length=MAX_LENGTH, verbose_name='Имя покупателя')
    buyer_middlename = models.CharField(max_length=MAX_LENGTH, blank=True, null=True, verbose_name='Отчество')

    comment = models.CharField(max_length=MAX_LENGTH, blank=True, null=True, verbose_name='Комментарий к заказу')
    delivery_address = models.CharField(max_length=MAX_LENGTH, verbose_name='Адрес доставки')
    delivery_type = models.CharField(max_length=15, choices=TYPE_DELIVERY, default=SHOP, verbose_name='Способ доставки')
    date_created = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    date_completed = models.DateTimeField(null=True, blank=True, verbose_name='Дата выполнения')

    books = models.ManyToManyField('Book', through='OrderItem', verbose_name='Книги')

    def __str__(self):
        return f"Заказ #{self.pk} — {self.buyer_lastname} {self.buyer_firstname}"

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-date_created']


class OrderItem(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT, verbose_name='Книга')
    order = models.ForeignKey(Order, on_delete=models.PROTECT, verbose_name='Заказ')
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')
    discount = models.PositiveIntegerField(default=0, verbose_name='Скидка (%)')

    def __str__(self):
        return f"{self.quantity} × {self.book.title} (Заказ #{self.order.pk})"

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'