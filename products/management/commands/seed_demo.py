from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, User
from products.models import Category, Manufacturer, Supplier, Unit, Product
from orders.models import PickupPoint, OrderStatus, Order


class Command(BaseCommand):
    help = 'Создаёт демонстрационные данные'

    def handle(self, *args, **options):
        clients_group, _ = Group.objects.get_or_create(name='Клиенты')
        managers_group, _ = Group.objects.get_or_create(name='Менеджеры')

        admin, created = User.objects.get_or_create(username='admin', defaults={
            'is_staff': True, 'is_superuser': True, 'email': 'admin@example.com'
        })
        if created:
            admin.set_password('admin12345')
            admin.save()

        client_user, created = User.objects.get_or_create(username='client', defaults={
            'first_name': 'Иван', 'last_name': 'Клиентов', 'email': 'client@example.com'
        })
        if created:
            client_user.set_password('client12345')
            client_user.save()
        client_user.groups.add(clients_group)

        manager_user, created = User.objects.get_or_create(username='manager', defaults={
            'first_name': 'Пётр', 'last_name': 'Менеджеров', 'email': 'manager@example.com'
        })
        if created:
            manager_user.set_password('manager12345')
            manager_user.save()
        manager_user.groups.add(managers_group)

        category = Category.objects.get_or_create(name='Кабели')[0]
        category2 = Category.objects.get_or_create(name='Автоматы')[0]
        manufacturer = Manufacturer.objects.get_or_create(name='ЭлектроКабель')[0]
        manufacturer2 = Manufacturer.objects.get_or_create(name='Энергия')[0]
        supplier = Supplier.objects.get_or_create(name='Склад Электро')[0]
        supplier2 = Supplier.objects.get_or_create(name='Поставка Плюс')[0]
        unit = Unit.objects.get_or_create(name='Штука', defaults={'abbreviation': 'шт'})[0]

        Product.objects.get_or_create(name='Кабель медный', defaults={
            'category': category, 'description': 'Кабель для электромонтажных работ',
            'manufacturer': manufacturer, 'supplier': supplier, 'price': 250, 'unit': unit, 'quantity': 15, 'discount': 0
        })
        Product.objects.get_or_create(name='Автоматический выключатель', defaults={
            'category': category2, 'description': 'Автомат на 16А',
            'manufacturer': manufacturer2, 'supplier': supplier2, 'price': 420, 'unit': unit, 'quantity': 8, 'discount': 10
        })
        Product.objects.get_or_create(name='Розетка белая', defaults={
            'category': category2, 'description': 'Бытовая розетка',
            'manufacturer': manufacturer2, 'supplier': supplier, 'price': 180, 'unit': unit, 'quantity': 20, 'discount': 0
        })

        pickup = PickupPoint.objects.get_or_create(name='ПВЗ Центр', defaults={'address': 'ул. Центральная, 1'})[0]
        pickup2 = PickupPoint.objects.get_or_create(name='ПВЗ Север', defaults={'address': 'пр. Северный, 7'})[0]

        new_status = OrderStatus.objects.get_or_create(name='Новый')[0]
        processing_status = OrderStatus.objects.get_or_create(name='В обработке')[0]
        done_status = OrderStatus.objects.get_or_create(name='Выдан')[0]

        product = Product.objects.get(name='Кабель медный')
        product2 = Product.objects.get(name='Автоматический выключатель')
        Order.objects.get_or_create(client=client_user, product=product, quantity=2, pickup_point=pickup, status=new_status)
        Order.objects.get_or_create(client=client_user, product=product2, quantity=1, pickup_point=pickup2, status=processing_status)

        self.stdout.write(self.style.SUCCESS('Демонстрационные данные созданы.'))
