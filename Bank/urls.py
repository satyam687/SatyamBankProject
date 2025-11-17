from django.contrib import admin
from django.urls import path
from . import views 
from .views import SignUpView,UserLoginView

urlpatterns = [
    path('', views.home),
    path('Bhome', views.bank_home),
    path('Ahome', views.atm_home),
    path('openAC', views.open_account),
    path('withdraw', views.withdraw),
    path('deposit', views.deposit),
    path('balanceEnq', views.balance_enq),
    path('changeMobile', views.change_mobile),
    path('fundTransfer', views.fund_transfer),
    path('closeAC', views.close_account),
    path('transaction', views.transaction),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),

]

