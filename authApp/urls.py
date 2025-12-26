
from django.contrib import admin
from django.urls import path
from .views import registerView, loginView, dashboardView, logoutView

urlpatterns = [
    path('register/', registerView, name='register'),
    path('', loginView, name='login'),
    path('dashboard/', dashboardView, name='dashboard'),
    path('logout/', logoutView, name='logout'),
]
