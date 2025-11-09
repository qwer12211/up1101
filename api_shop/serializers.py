from rest_framework import serializers
from django.contrib.auth.models import User
from shop.models import (
    Category, Collection, Series, Supplier,
    Book, Order, OrderItem, Publisher
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class CollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collection
        fields = ['id', 'name', 'description']


class SeriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Series
        fields = ['id', 'name']


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id', 'name', 'country', 'website']


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ['id', 'name', 'contact_info', 'photo']


class BookSerializer(serializers.ModelSerializer):
    price = serializers.DecimalField(label='Цена', max_digits=10, decimal_places=2)

    genre = CategorySerializer(read_only=True)
    collection = CollectionSerializer(read_only=True)
    series = SeriesSerializer(read_only=True)
    publisher = PublisherSerializer(read_only=True)
    supplier = SupplierSerializer(read_only=True)

    genre_id = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), source='genre', write_only=True)
    collection_id = serializers.PrimaryKeyRelatedField(queryset=Collection.objects.all(), source='collection', write_only=True, required=False, allow_null=True)
    series_id = serializers.PrimaryKeyRelatedField(queryset=Series.objects.all(), source='series', write_only=True, required=False, allow_null=True)
    publisher_id = serializers.PrimaryKeyRelatedField(queryset=Publisher.objects.all(), source='publisher', write_only=True, required=False, allow_null=True)
    supplier_id = serializers.PrimaryKeyRelatedField(queryset=Supplier.objects.all(), source='supplier', write_only=True, required=False, allow_null=True)

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'description', 'price', 'cover',
            'pages', 'isbn', 'publish_year', 'create_date', 'is_available',
            'genre', 'genre_id', 'collection', 'collection_id',
            'series', 'series_id', 'publisher', 'publisher_id',
            'supplier', 'supplier_id'
        ]


class OrderItemSerializer(serializers.ModelSerializer):
    book = BookSerializer(read_only=True)
    book_id = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(),
        source='book',
        write_only=True
    )

    class Meta:
        model = OrderItem
        fields = ['id', 'book', 'book_id', 'quantity', 'discount']


class OrderSerializer(serializers.ModelSerializer):
    orderitem_set = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()

    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source='user',
        write_only=True,
        required=False
    )

    class Meta:
        model = Order
        fields = [
            'id', 'buyer_lastname', 'buyer_firstname', 'buyer_middlename',
            'delivery_address', 'delivery_type', 'comment',
            'date_created', 'date_completed',
            'user', 'user_id', 'orderitem_set', 'total_price'
        ]

    def get_total_price(self, obj):
        total = 0
        for item in obj.orderitem_set.all():
            if item.book and item.book.price is not None:
                price = float(item.book.price)
                total += price * item.quantity * (100 - item.discount) / 100
        return round(total, 2)