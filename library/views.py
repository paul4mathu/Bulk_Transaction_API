from django.shortcuts import render
from library.models import Accounts, Transactions
from library.serializers import AccountBulkSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import transaction

@api_view(['POST'])
def bulk_Transactions(request):
    serializer=AccountBulkSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors,status=400)
    data = serializer.validated_data

    with transaction.atomic():
        all_transactions=[]
        for account_data in data['accounts']:
            account=Accounts.objects.create(name=account_data['name'],account_number=account_data['account_number'])
            for transaction_data in account_data['transactions']:
                all_transactions.append(Transactions(
                    reference=transaction_data['reference'],
                    amount=transaction_data['amount'],
                    transaction_type=transaction_data['transaction_type'],
                    description=transaction_data['description'],
                    account=account,
                ))
        Transactions.objects.bulk_create(all_transactions)

    return Response({ 'message':'Transaction Successful','transactions_created':len(all_transactions)},status=201)    