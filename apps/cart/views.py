from django.shortcuts import render, redirect
import requests


def cart_view(request):
    cart = request.session.get('cart', {})
    return render(request, 'cart/cart.html', {'cart': cart})

from django.shortcuts import redirect
from apps.products.models import Product


def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'title': product.title,
            'price': float(product.price),
            'thumbnail': product.thumbnail,
            'quantity': 1
        }

    request.session['cart'] = cart

    return redirect('home')
def buy_now(request, id):
    return redirect("cart")
from django.http import JsonResponse
import json
from .models import Cart   # ✅ import model

def update_cart(request, item_id):
    import json
    from django.http import JsonResponse

    cart = request.session.get('cart', {})
    data = json.loads(request.body)
    action = data.get("action")

    if item_id in cart:

        if action == "increase":
            cart[item_id]['quantity'] += 1

        elif action == "decrease":
            if cart[item_id]['quantity'] > 1:
                cart[item_id]['quantity'] -= 1
            else:
                del cart[item_id]
                request.session['cart'] = cart
                return JsonResponse({"deleted": True})

        request.session['cart'] = cart

        return JsonResponse({"quantity": cart[item_id]['quantity']})

    return JsonResponse({"error": "not found"})