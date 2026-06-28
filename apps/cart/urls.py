from django.urls import path
from . import views

urlpatterns = [
    path('', views.cart_view, name='cart'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path("buy-now/<int:id>/", views.buy_now, name="buy_now"),
    path('update/<str:item_id>/', views.update_cart, name='update_cart'),
    ]