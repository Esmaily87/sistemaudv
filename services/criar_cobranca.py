import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")

url = "https://api-sandbox.asaas.com/v3/payments"

headers = {
    "accept": "application/json",
    "content-type": "application/json",
    "access_token": ASAAS_API_KEY
}

data = {
    "customer": "cus_000007316041",   # ID do cliente no Asaas
    "billingType": "PIX",                 # PIX, BOLETO, CREDIT_CARD etc.
    "value": 49.90,                       # valor da cobrança
    "dueDate": "2025-12-20",              # data de vencimento
    "description": "Mensalidade da associação"
}

response = requests.post(url, headers=headers, json=data)

print(response.status_code)
print(response.json())
