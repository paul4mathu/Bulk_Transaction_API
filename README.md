# Bulk_Transaction_API

Django REST API that accepts a list of accounts, each with a nested list of transactions, and inserts them 
all in a single API call. 

#setup

1.clone the repository navigate into it:

    git clone https://github.com/paul4mathu/Bulk_Transaction_API.git
    
    cd Bulk_Transaction_API
    
2.create virtual Env:

    python -m venv venv
    
    activate: venv\Scripts\Activate.ps1 - Windows
    
3.Install dependencies:

    pip install -r requirements.txt
    
4.Apply migrations:
    python manage.py migrate
    
5.create superuser to view dashboard:
    python manage.py createsuperuser
    
6.run development server:
    python manage.py runserver

## Api Endpoint

POST /api/transactions/bulk/

Request body:

    {  
      "accounts":[
        {
          "name": "John Mwangi",
          "account_number": "KE001234",
          "transactions": [
            {
              "reference": "TXN-001",
              "amount": "1500.00",
              "transaction_type": "credit",
              "description": "Salary payment"
            }
          ]
        }
      ]
    }


success message:
Transaction Successful and the number of transactions created will be displayed

To test:
run: Python manage.py test

rejects invalid transaction_types and shows successful bulk creation

Design:

amount- uses DecimalField - to avoid floating point rounding errors.

validation happens through the nested DRF serializer.
