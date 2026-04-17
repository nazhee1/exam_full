from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class PickupPoint(models.Model):
    name = models.CharField(max_length=150, verbose_name='Пункт выдачи')
    address = models.CharField(max_length=255, verbose_name='Адрес')

    class Meta:
        verbose_name = 'Пункт выдачи'
        verbose_name_plural = 'Пункты выдачи'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.address})'


class OrderStatus(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Статус')

    class Meta:
        verbose_name = 'Статус заказа'
        verbose_name_plural = 'Статусы заказов'
        ordering = ['id']

    def __str__(self):
        return self.name


class Order(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='Клиент')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Товар')
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.PROTECT, verbose_name='Пункт выдачи')
    status = models.ForeignKey(OrderStatus, on_delete=models.PROTECT, verbose_name='Статус')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заказ #{self.pk} - {self.product.name}'

    @property
    def total_price(self):
        return self.product.final_price * self.quantity
