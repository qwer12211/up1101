from django.conf import settings
from shop.models import Book  # ← Заменили Items на Book


class Basket:
    """
    Корзина покупок для книг.
    Хранит ID книги, количество и цену.
    """

    def __init__(self, request):
        self.session = request.session
        basket = self.session.get(settings.BASKET_SESSION_ID)
        if not basket:
            # Создаём пустую корзину в сессии
            basket = self.session[settings.BASKET_SESSION_ID] = {}
        self.basket = basket

    def __iter__(self):
        """
        Итерация по элементам корзины.
        Подгружаем объекты Book из БД и добавляем их в корзину.
        """
        book_ids = self.basket.keys()
        books = Book.objects.filter(pk__in=book_ids)  # ← Book вместо Items
        basket = self.basket.copy()

        for book in books:
            basket[str(book.pk)]['book'] = book  # ← 'book' вместо 'product'

        for item in basket.values():
            item['price'] = float(item['price'])
            item['total_price'] = item['price'] * int(item['count'])
            yield item

    def __len__(self):
        """Общее количество книг в корзине"""
        return sum(int(item['count']) for item in self.basket.values())

    def save(self):
        """Сохранить корзину в сессию"""
        self.session[settings.BASKET_SESSION_ID] = self.basket
        self.session.modified = True

    def add(self, book, count=1, update_count=False):
        """
        Добавить книгу в корзину или обновить количество.
        """
        book_id = str(book.id)
        if book_id not in self.basket:
            self.basket[book_id] = {
                'count': 0,
                'price': str(book.price)  # ← book.price
            }

        if update_count:
            self.basket[book_id]['count'] = count
        else:
            self.basket[book_id]['count'] += count

        self.save()

    def remove(self, book):
        """Удалить книгу из корзины"""
        book_id = str(book.id)
        if book_id in self.basket:
            del self.basket[book_id]
            self.save()

    def get_total_price(self):
        """Общая стоимость всех книг в корзине"""
        return sum(
            float(item['price']) * int(item['count'])
            for item in self.basket.values()
        )

    def clear(self):
        """Очистить корзину полностью"""
        del self.session[settings.BASKET_SESSION_ID]
        self.session.modified = True