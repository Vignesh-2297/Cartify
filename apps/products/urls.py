from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin-products/', views.admin_products, name='admin_products'),
    path('wishlist/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),
    path('wishlist/', views.wishlist_view, name='wishlist'),
]