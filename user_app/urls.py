from django.contrib import admin
from django.urls import include, path
from . import views

urlpatterns = [
    path('', views.login_page, name='login_page'),
    path('register/', views.register, name='register'),
    path('logout_view/', views.logout_view, name='logout_view'),
    path('home/', views.home, name='home'),
]
