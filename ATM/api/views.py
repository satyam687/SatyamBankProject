from rest_framework import viewsets
from ATM.api.serializers import AtmdetailsSerializer 
from ATM.models import ATM_Details
class AtmdetailCRUDCBV(viewsets.ModelViewSet):
 queryset=ATM_Details.objects.all()
 serializer_class=AtmdetailsSerializer

 