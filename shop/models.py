from django.conf import settings
from django.db import models

class Color(models.Model):
    name = models.CharField("Цвет", max_length=40, unique=True)
    def __str__(self): return self.name
    class Meta: verbose_name = "цвет"; verbose_name_plural = "цвета"

class Size(models.Model):
    name = models.CharField("Размер", max_length=3, unique=True)
    def __str__(self): return self.name
    class Meta: verbose_name = "размер"; verbose_name_plural = "размеры"

class Product(models.Model):
    name = models.CharField("Название костюма", max_length=120)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    color = models.ForeignKey(Color, verbose_name="Цвет", on_delete=models.PROTECT)
    is_active = models.BooleanField("Показывать в каталоге", default=True)
    def __str__(self): return self.name
    @property
    def total_stock(self):
        return sum(v.stock for v in self.variants.all())
    class Meta: verbose_name = "костюм"; verbose_name_plural = "костюмы"

    @property
    def default_photo(self):
        return {
            "Классический чёрный костюм": "shop/suits/mannequin-black.webp",
            "Тёмно-синий костюм": "shop/suits/mannequin-navy.webp",
            "Серый костюм": "shop/suits/mannequin-gray.webp",
            "Бордовый костюм": "shop/suits/mannequin-burgundy.webp",
            "Изумрудный костюм": "shop/suits/mannequin-emerald-green.webp",
            "Бежевый костюм": "shop/suits/mannequin-sand-beige.webp",
            "Коричневый костюм": "shop/suits/mannequin-chocolate-brown.webp",
            "Голубой костюм": "shop/suits/mannequin-sky-blue.webp",
            "Кремовый костюм": "shop/suits/mannequin-ivory-cream.webp",
            "Оливковый костюм": "shop/suits/mannequin-olive-green.webp",
            "Сливовый костюм": "shop/suits/mannequin-deep-plum-purple.webp",
            "Терракотовый костюм": "shop/suits/mannequin-terracotta-rust.webp",
            "Пыльно-розовый костюм": "shop/suits/mannequin-dusty-pink.webp",
            "Костюм оверсайз — графитовый с лаймовыми лампасами": "shop/suits/mannequin-oversize-graphite.webp",
            "Костюм оверсайз — кобальтовый с белыми вставками": "shop/suits/mannequin-oversize-cobalt.webp",
            "Костюм оверсайз — бордовый с чёрными лацканами": "shop/suits/mannequin-oversize-burgundy.webp",
            "Костюм оверсайз — песочный с джинсовыми вставками": "shop/suits/mannequin-oversize-sand.webp",
            "Костюм оверсайз — оливковый с оранжевыми вставками": "shop/suits/mannequin-oversize-olive.webp",
            "Костюм оверсайз — сливовый с лавандовыми вставками": "shop/suits/mannequin-oversize-plum.webp",
            "Костюм оверсайз — кремовый с шахматными вставками": "shop/suits/mannequin-oversize-cream.webp",
            "Костюм оверсайз — чёрный с красными вставками": "shop/suits/mannequin-oversize-black.webp",
            "Костюм оверсайз — бирюзовый с песочными вставками": "shop/suits/mannequin-oversize-teal.webp",
            "Костюм оверсайз — шоколадный с медными вставками": "shop/suits/mannequin-oversize-chocolate.webp",
            "Костюм оверсайз — серый с клетчатыми вставками": "shop/suits/mannequin-oversize-gray.webp",
            "Костюм оверсайз — горчичный с синими вставками": "shop/suits/mannequin-oversize-mustard.webp",
            "Костюм оверсайз — розовый с бордовыми вставками": "shop/suits/mannequin-oversize-pink.webp",
            "Костюм оверсайз — изумрудный с золотистыми вставками": "shop/suits/mannequin-oversize-emerald.webp",
            "Костюм оверсайз — молочный с кобальтовыми вставками": "shop/suits/mannequin-oversize-milk.webp",
            "Серый костюм с длинными рукавами": "shop/suits/mannequin-budget-gray.webp",
            "Бежевый костюм с накладными карманами": "shop/suits/mannequin-budget-beige.webp",
            "Синий костюм с короткими брюками": "shop/suits/mannequin-budget-blue.webp",
            "Коричневый костюм в крупную клетку": "shop/suits/mannequin-budget-brown.webp",
            "Оливковый костюм с блестящей тканью": "shop/suits/mannequin-budget-olive.webp",
            "Приталенный костюм — графитовый в тонкую полоску": "shop/suits/mannequin-slim-pinstripe.webp",
            "Приталенный костюм — синий в клетку": "shop/suits/mannequin-slim-navy-check.webp",
            "Приталенный костюм — светло-серый меланж": "shop/suits/mannequin-slim-gray.webp",
            "Приталенный костюм — коньячный": "shop/suits/mannequin-slim-cognac.webp",
            "Приталенный костюм — винный": "shop/suits/mannequin-slim-wine.webp",
            "Приталенный костюм — хвойно-зелёный": "shop/suits/mannequin-slim-pine.webp",
            "Приталенный костюм — стальной голубой": "shop/suits/mannequin-slim-steel.webp",
            "Приталенный костюм — кофейный в ёлочку": "shop/suits/mannequin-slim-herringbone.webp",
            "Приталенный костюм — светло-песочный": "shop/suits/mannequin-slim-sand.webp",
            "Приталенный костюм — тёмно-фиолетовый": "shop/suits/mannequin-slim-aubergine.webp",
        }.get(self.name)


class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name="images", verbose_name="Костюм", on_delete=models.CASCADE)
    image = models.ImageField("Фотография", upload_to="products/")
    class Meta: verbose_name = "фотография"; verbose_name_plural = "фотографии"

class ProductVariant(models.Model):
    product = models.ForeignKey(Product, related_name="variants", verbose_name="Костюм", on_delete=models.CASCADE)
    size = models.ForeignKey(Size, verbose_name="Размер", on_delete=models.PROTECT)
    stock = models.PositiveIntegerField("Остаток", default=0)
    def __str__(self): return f"{self.product} — {self.size}"
    class Meta:
        verbose_name = "размер и остаток"; verbose_name_plural = "размеры и остатки"
        constraints = [models.UniqueConstraint(fields=["product","size"], name="unique_product_size")]

class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name="shop_cart", verbose_name="Покупатель", on_delete=models.CASCADE)
    class Meta: verbose_name = "корзина"; verbose_name_plural = "корзины"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, verbose_name="Товар и размер")
    quantity = models.PositiveIntegerField("Количество", default=1)
    @property
    def line_total(self):
        return self.variant.product.price * self.quantity
    class Meta:
        verbose_name = "позиция корзины"; verbose_name_plural = "позиции корзины"
        constraints = [models.UniqueConstraint(fields=["cart","variant"], name="unique_cart_variant")]

class Order(models.Model):
    STATUSES = [("ordered","Оформлен"),("confirmed","Подтверждён"),("shipping","В доставке"),("delivered","Доставлен")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="shop_orders", on_delete=models.PROTECT, verbose_name="Покупатель")
    created_at = models.DateTimeField("Дата оформления", auto_now_add=True)
    status = models.CharField("Статус", max_length=20, choices=STATUSES, default="ordered")
    total_price = models.DecimalField("Сумма", max_digits=12, decimal_places=2, default=0)
    recipient_name = models.CharField("Получатель", max_length=120, blank=True)
    phone = models.CharField("Телефон", max_length=30, blank=True)
    address = models.CharField("Адрес доставки", max_length=255, blank=True)
    class Meta: verbose_name = "заказ"; verbose_name_plural = "заказы"; ordering = ["-created_at"]

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name="Костюм")
    size = models.ForeignKey(Size, on_delete=models.PROTECT, verbose_name="Размер")
    price = models.DecimalField("Цена при покупке", max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField("Количество")
    class Meta: verbose_name = "позиция заказа"; verbose_name_plural = "позиции заказов"
