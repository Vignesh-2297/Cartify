from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .models import Order, OrderItem
from django.http import JsonResponse
import json




def place_order(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart')

    total = 0

    order = Order.objects.create(
        user=request.user,
        total_price=0
    )

    for key, item in cart.items():
        total += item['price'] * item['quantity']

        OrderItem.objects.create(
            order=order,
            product_id=key,
            product_name=item['title'],
            price=item['price'],
            quantity=item['quantity']
        )

    order.total_price = total
    order.save()

    request.session['cart'] = {}

    return redirect('user_orders')
def user_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "orders/user_orders.html", {"orders": orders})
@login_required
def admin_orders(request):
    orders = Order.objects.prefetch_related('items').all()
    return render(request, 'orders/admin_orders.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order_items = order.items.all()
    for item in order_items:
        item.total = item.price * item.quantity
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'order_items': order_items
    })

def update_order_status(request, order_id):
    data = json.loads(request.body)
    status = data.get("status")

    order = Order.objects.get(id=order_id)
    order.status = status
    order.save()

    return JsonResponse({"status": "updated"})