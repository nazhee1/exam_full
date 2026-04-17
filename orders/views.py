from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import OrderForm
from .models import Order, OrderStatus
from products.views import get_user_role


def _can_manage_orders(user):
    role = get_user_role(user)
    return role in ['admin', 'manager']


@login_required
def order_list(request):
    role = get_user_role(request.user)
    if role == 'guest':
        messages.error(request, 'У вас нет доступа к заказам.')
        return redirect('products:product_list')

    orders = Order.objects.select_related('client', 'product', 'pickup_point', 'status')
    if role == 'client':
        orders = orders.filter(client=request.user)

    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'user_role': role,
    })


@login_required
def order_create(request):
    role = get_user_role(request.user)
    if role not in ['admin', 'client']:
        messages.error(request, 'Создавать заказы может только клиент или администратор.')
        return redirect('orders:order_list')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.client = request.user
            order.status = OrderStatus.objects.get(name='Новый')
            order.product.quantity -= order.quantity
            order.product.save()
            order.save()
            messages.success(request, 'Заказ успешно создан.')
            return redirect('orders:order_list')
    else:
        form = OrderForm()

    return render(request, 'orders/order_form.html', {'form': form, 'title': 'Создать заказ'})


@login_required
def order_update_status(request, pk):
    if not _can_manage_orders(request.user):
        messages.error(request, 'У вас нет прав для изменения статуса заказа.')
        return redirect('orders:order_list')

    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        status_id = request.POST.get('status')
        status = get_object_or_404(OrderStatus, pk=status_id)
        order.status = status
        order.save()
        messages.success(request, 'Статус заказа обновлён.')
        return redirect('orders:order_list')

    return render(request, 'orders/order_status_form.html', {
        'order': order,
        'statuses': OrderStatus.objects.all(),
    })
