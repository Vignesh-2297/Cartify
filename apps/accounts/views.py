from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
import time
User = get_user_model()

from django.contrib import messages


# 🔹 Register View
def register_view(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone=request.POST.get('phone')

        # Check existing username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('register')

        # Check existing email
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'accounts/register.html')


# 🔹 Login View (Username OR Email)
import random
from django.core.mail import send_mail
from django.conf import settings

def login_view(request):

    if request.method == "POST":

        identifier = request.POST.get('username')
        password = request.POST.get('password')

        # Check if login with email
        if '@' in identifier:
            try:
                user_obj = User.objects.get(email=identifier)
                username = user_obj.username
            except User.DoesNotExist:
                messages.error(request, "Invalid credentials")
                return redirect('login')

        else:
            username = identifier

        user = authenticate(request, username=username, password=password)

        if user is not None:

            otp = random.randint(100000, 999999)

            request.session['otp'] = otp
            request.session['user_id'] = user.id
            request.session['otp_time'] = time.time()  
            send_mail(
                'Your Login OTP',
                f'Your OTP is {otp}',
                settings.EMAIL_HOST_USER,
                [user.email],
                fail_silently=False,
            )

            return redirect('verify_email_otp')

        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'accounts/login.html')

#resend_otp
def resend_otp(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    otp = random.randint(100000,999999)

    request.session['otp'] = str(otp)
    request.session['otp_time'] = time.time()

    send_mail(
        'Your New OTP',
        f'Your new OTP is {otp}',
        settings.EMAIL_HOST_USER,
        [user.email],
        fail_silently=False,
    )

    messages.success(request, "OTP sent to your email", extra_tags="otp")

    return redirect('verify_email_otp')

# 🔹 Logout View
def logout_view(request):
    logout(request)
    return redirect('home')
#verification of user
from django.contrib.auth import login

def verify_email_otp(request):

    if request.method == "POST":

        user_otp = request.POST.get('otp')
        session_otp = str(request.session.get('otp'))
        otp_time = request.session.get('otp_time')

        # OTP expired after 5 minutes
        if time.time() - otp_time > 300:
            messages.error(request, "OTP expired. Please login again.")
            return redirect('login')

        if user_otp == session_otp:

            user_id = request.session.get('user_id')
            user = User.objects.get(id=user_id)

            login(request, user)

            # Clear session data
            request.session.pop('otp', None)
            request.session.pop('user_id', None)

            return redirect('home')   # 👈 change to your homepage

        else:
            messages.error(request, "Invalid OTP")

    return render(request, 'accounts/verify_otp.html')
#forgot password
def forgot_password(request):

    if request.method == "POST":

        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)

            otp = random.randint(100000,999999)

            request.session['reset_otp'] = str(otp)
            request.session['reset_email'] = email
            request.session['otp_time'] = time.time()

            send_mail(
                'Password Reset OTP',
                f'Your OTP is {otp}',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            messages.success(request,"OTP sent to your email")
            return redirect('verify_reset_otp')

        except User.DoesNotExist:
            messages.error(request,"Email not registered")

    return render(request,'accounts/forgot_password.html')

#verify reset password
def verify_reset_otp(request):

    if request.method == "POST":

        user_otp = request.POST.get('otp')
        session_otp = request.session.get('reset_otp')
        otp_time = request.session.get('otp_time')

        if time.time() - otp_time > 300:
            messages.error(request,"OTP expired")
            return redirect('forgot_password')

        if user_otp == session_otp:
            return redirect('reset_password')

        else:
            messages.error(request,"Invalid OTP")

    return render(request,'accounts/verify_reset_otp.html')

#reset pass
def reset_password(request):

    if request.method == "POST":

        password = request.POST.get('password')
        email = request.session.get('reset_email')

        user = User.objects.get(email=email)

        user.set_password(password)
        user.save()

        messages.success(request, "Password reset successful", extra_tags="reset")
        return redirect('login')

    return render(request,'accounts/reset_password.html')


@login_required
def profile(request):
    return render(request, "accounts/profile.html")