from rest_framework import serializers

class TransactionInputSerializer(serializers.Serializer):
    reference=serializers.CharField(max_length=255)
    amount=serializers.DecimalField(max_digits=10,decimal_places=2)
    transaction_type=serializers.ChoiceField(choices=[('credit','Credit'),('debit','Debit')])
    description=serializers.CharField()

class AccountInputSerializer(serializers.Serializer):
    name=serializers.CharField(max_length=255)
    account_number=serializers.CharField(max_length=255)
    transactions= TransactionInputSerializer(many=True)

    
class AccountBulkSerializer(serializers.Serializer):
    accounts=AccountInputSerializer(many=True)
