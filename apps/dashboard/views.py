from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):

    if request.user.is_staff:
        return render(request,'admin_dashboard.html')

    else:
        return render(request,'user_dashboard.html')
def user_orders(request):
    return render(request, "dashboard/user_orders.html")