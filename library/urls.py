from django.urls import path
from library.views import bulk_Transactions

urlpatterns=[
    path('transactions/bulk/' , bulk_Transactions, name='Transactions_bulk'),
]