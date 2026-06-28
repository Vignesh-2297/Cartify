import requests
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Wishlist


def home(request):

    products = Product.objects.all()

    return render(request, "products/home.html", {
        "products": products
    })

@login_required
def admin_products(request):

    products = Product.objects.all().order_by('-id')

    return render(request, "products/admin_products.html", {
        "products": products
    })


def import_products():

    import requests
    from .models import Product

    url = "https://dummyjson.com/products"
    response = requests.get(url)
    data = response.json()

    for p in data['products']:

        Product.objects.update_or_create(
            title=p.get('title'),
            defaults={
                "description": p.get('description', ''),
                "price": p.get('price', 0),
                "category": p.get('category', ''),
                "brand": p.get('brand', ''),
                "rating": p.get('rating', 0),
                "stock": p.get('stock', 0),
                "thumbnail": p.get('thumbnail', '')
            }
        )
@login_required
def toggle_wishlist(request, product_id):
    product = Product.objects.get(id=product_id)

    wishlist_item = Wishlist.objects.filter(user=request.user, product=product)

    if wishlist_item.exists():
        wishlist_item.delete()   # remove
    else:
        Wishlist.objects.create(user=request.user, product=product)  # add

    return redirect('home')  # your products page
# products/views.py

@login_required
def wishlist_view(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})