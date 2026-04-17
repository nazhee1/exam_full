from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse
from products.models import Category, Manufacturer, Supplier, Unit, Product
from .models import OrderStatus, PickupPoint, Order


class OrdersSmokeTest(TestCase):
    def setUp(self):
        self.client_user = User.objects.create_user(username='client1', password='pass12345')
        group, _ = Group.objects.get_or_create(name='Клиенты')
        self.client_user.groups.add(group)
        category = Category.objects.create(name='Кабели')
        manufacturer = Manufacturer.objects.create(name='ЭлектроКабель')
        supplier = Supplier.objects.create(name='Склад Электро')
        unit = Unit.objects.create(name='Штука', abbreviation='шт')
        self.product = Product.objects.create(
            name='Кабель медный', category=category, manufacturer=manufacturer, supplier=supplier,
            unit=unit, price=100, quantity=10, discount=0
        )
        self.pickup = PickupPoint.objects.create(name='ПВЗ Центр', address='ул. Центральная, 1')
        self.status = OrderStatus.objects.create(name='Новый')

    def test_client_can_create_order(self):
        self.client.login(username='client1', password='pass12345')
        response = self.client.post(reverse('orders:order_create'), {
            'product': self.product.pk, 'quantity': 2, 'pickup_point': self.pickup.pk
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Order.objects.count(), 1)
