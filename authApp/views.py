from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import authUserModel

def registerView(request):
    if request.method == "POST":
        username = request.POST.get('username')
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        age = request.POST.get('age')
        phone = request.POST.get('phone')
        user_role = request.POST.get('user_role')
        
        user_exists = authUserModel.objects.filter(username=username).exists()
        email_exists = authUserModel.objects.filter(email=email).exists()
        
        if user_exists and email_exists:
            messages.warning(request, 'Username or Email Esixts!')
            return redirect('register')
        if password == confirm_password:
            authUserModel.objects.create_user(
                username = username,
                full_name = full_name,
                email = email,
                password = confirm_password,
                age = age,
                phone = phone,
                user_role = user_role,
            )
            messages.success(request, 'Register Completed Successfull!')
            return redirect('login')
        else:
            messages.warning(request, 'Password do not Match!')
            return redirect('register')    
    return render(request, 'auth/register.html')

def loginView(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(username=username, password=password)
        
        if user:
            login(request, user)
            messages.success(request, 'Login Successfull.')
            return redirect('dashboard')
        else:
            messages.warning(request, 'Invalid Credentials!')
            return redirect('login')  
    return render(request, 'auth/login.html')

@login_required
def dashboardView(request):
    
    return render(request, 'auth/dashboard.html')

def logoutView(request):
    logout(request)
    messages.success(request, 'Logout Successfull.')
    return redirect('login')