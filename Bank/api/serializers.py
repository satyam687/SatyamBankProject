from rest_framework.serializers import ModelSerializer
from Bank.models import Bank_Details ,Transact_Details
class BankdetailsSerializer(ModelSerializer):
 class Meta:
  model = Bank_Details
  fields='__all__'  

class TransactdetailsSerializer(ModelSerializer):
 class Meta:
  model = Transact_Details
  fields= ['Account','Amount','Debit_Credit','date','id']


