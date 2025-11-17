from django.contrib import admin
from django.urls import path
from ATM import views
from .views import SignUpView, UserLoginView

 

urlpatterns = [

    path('', views.home,name='home'),
    path('atm/generatePin', views.generate_pin),
    path('atm/withdraw', views.withdraw),
    path('atm/deposit', views.deposit),
    path('atm/balanceEnq', views.balance_enq),
    path('atm/transaction', views.transaction),
    path('atm/about', views.about),
    path('atm/other', views.other),
    path('atm/signup/', SignUpView.as_view(), name='signup'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('atm/logout/', views.logout_view, name='logout'),


   ]
