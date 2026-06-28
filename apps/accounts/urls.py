from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('verify-otp/', views.verify_email_otp, name='verify_email_otp'),
    path('logout/', views.logout_view, name='logout'),
    path("profile/", views.profile, name="profile"),
    path("resend-otp/",views.resend_otp,name='resend_otp'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('verify-reset-otp/', views.verify_reset_otp, name='verify_reset_otp'),
    path('reset-password/', views.reset_password, name='reset_password'),
]