from django.urls import path,include
from rest_framework import routers
from ATM.api.views import  AtmdetailCRUDCBV
 
router=routers.DefaultRouter()
router.register('atm',AtmdetailCRUDCBV)
 
 
urlpatterns = [
        
        path('',include(router.urls))
]