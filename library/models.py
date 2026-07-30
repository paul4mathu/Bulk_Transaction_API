from django.db import models

# Create your models here.
class Accounts(models.Model):
    name=models.CharField(max_length=255)
    account_number=models.CharField(max_length=255)

    def __str__(self):
        return self.name
 
class Transactions(models.Model):
    Transaction_Choice=[
        ('credit','Credit'),
        ('debit','Debit'),
    ]
    reference=models.CharField(max_length=255)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    transaction_type=models.CharField(max_length=255, choices=Transaction_Choice)
    description=models.TextField()
    account=models.ForeignKey(Accounts, on_delete=models.CASCADE, related_name='transactions')

    def __str__(self):
        return f"{self.transaction_type}-{self.amount} for {self.account.name}"