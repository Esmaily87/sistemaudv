from dotenv import load_dotenv
import os
import requests

load_dotenv()

ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")

url = "https://api-sandbox.asaas.com/v3/customers"

headers = {
    "accept": "application/json",
    "content-type": "application/json",
    "access_token": ASAAS_API_KEY
}

data = {
    "name": "Giovani Daniel Negreiros Peixoto",
    "email": "gd@mail.com",
    "cpfCnpj": "712.821.222-15"
}

response = requests.post(url, headers=headers, json=data)

print(response.status_code)
print(response.text)
