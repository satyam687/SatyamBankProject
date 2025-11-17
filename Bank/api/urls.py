from django.urls import path,include
from rest_framework import routers
from Bank.api.views import BankdetailCRUDCBV  
from Bank.api.views import TransactCRUDCBV
router=routers.DefaultRouter()
router.register('bank',BankdetailCRUDCBV)
router.register('trans',TransactCRUDCBV)
 
urlpatterns = [
        
        path('',include(router.urls))
]