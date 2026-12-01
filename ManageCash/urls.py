from django.urls import path
from .views import *


urlpatterns = [
    path('registration/',registration,name='registration'),
    path('login/',user_login,name='login'),
    path('dashboard/',dashboard,name='dashboard'),
    path('add_cash/',add_cash,name='add_cash'),
    path('add_expense/',add_expense,name='add_expense'),
    path('profile/',profile,name='profile'),
    path('change_password/',change_password,name='change_password'),
    path('logout/',user_logout,name='logout'),
]