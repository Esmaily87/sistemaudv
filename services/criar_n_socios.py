import requests
import json
from dotenv import load_dotenv
import os
import pandas as pd
import time

load_dotenv()
ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")

url = "https://api-sandbox.asaas.com/v3/customers"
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
        "name": row["name"],
        "email": row["email"],
        "cpfCnpj": row["cpfCnpj"],
        "phone": str(row["phone"])
    }

    response = requests.post(url, headers=headers, json=data)

    print(f"Enviando {row['name']} ... Status {response.status_code}")
    print(response.text)
    print("-" * 60)

    time.sleep(0.4)  # pequeno delay para evitar limite API (opcional)
