from rest_framework.test import APITestCase
from rest_framework import status
from library.models import Accounts, Transactions
# Create your tests here.

class BulkTransactionTests(APITestCase):

    def test_creates_accounts_and_transactions(self):
        payload = {
            "accounts": [
                {
                    "name": "John Mwangi",
                    "account_number": "KE001234",
                    "transactions": [
                        {"reference": "TXN-001", "amount": "1500.00", "transaction_type": "credit", "description": "Salary payment"},
                        {"reference": "TXN-002", "amount": "250.50", "transaction_type": "debit", "description": "Utility bill"},
                    ]
                },
                {
                    "name": "Grace Wanjiru",
                    "account_number": "KE005678",
                    "transactions": [
                        {"reference": "TXN-003", "amount": "4200.00", "transaction_type": "credit", "description": "Freelance payment"},
                    ]
                }
            ]
        }
        response = self.client.post('/api/transactions/bulk/', payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Accounts.objects.count(), 2)
        self.assertEqual(Transactions.objects.count(), 3)
        self.assertEqual(response.data['transactions_created'], 3)

    def test_rejects_invalid_transaction_type(self):
        payload = {
            "accounts": [
                {
                    "name": "Test User",
                    "account_number": "KE999999",
                    "transactions": [
                        {"reference": "TXN-BAD", "amount": "100.00", "transaction_type": "refund", "description": "Should fail"}
                    ]
                }
            ]
        }
        response = self.client.post('/api/transactions/bulk/', payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Accounts.objects.count(), 0)
        self.assertEqual(Transactions.objects.count(), 0)

    def test_rejects_missing_account_number(self):
        payload = {
            "accounts": [
                {
                    "name": "Test User",
                    "transactions": []
                }
            ]
        }
        response = self.client.post('/api/transactions/bulk/', payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Accounts.objects.count(), 0)