import time
import requests
import json
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()
ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")

url = "https://api-sandbox.asaas.com/v3/payments"

headers = {
    "accept": "application/json",
    "content-type": "application/json",
    "access_token": ASAAS_API_KEY
}

# Lê o CSV
df = pd.read_csv("socios.csv")

# Percorre linha por linha
for index, row in df.iterrows():
    data = {
        "customer": row["id"],   # ID do cliente no Asaas
        "billingType": "BOLETO",                 # PIX, BOLETO, CREDIT_CARD etc.
        "value": 49.90,                       # valor da cobrança
        "dueDate": "2025-12-10",              # data de vencimento
        "description": "Mensalidade da associação"
    }

    response = requests.post(url, headers=headers, json=data)
    print(f"Criando boleto de: {row['name']} ... Status {response.status_code}")
    print(response.text)
    print("-" * 60)

time.sleep(0.4)
