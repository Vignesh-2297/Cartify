from django.urls import path
from . import views

urlpatterns = [
    path('admin-orders/', views.admin_orders, name='admin_orders'),
    path("place-order/", views.place_order, name="place_order"),
    path("user-order/",views.user_orders,name="user_orders"),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('update-status/<int:order_id>/', views.update_order_status, name='update_order_status'),
]