from rest_framework.serializers import ModelSerializer
from ATM.models import ATM_Details 
class AtmdetailsSerializer(ModelSerializer):
 class Meta:
  model = ATM_Details
  fields=['Account_Number','Mobile','Amount']
         
 