import requests
from dotenv import load_dotenv
import os

load_dotenv()
ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")

url = "https://api-sandbox.asaas.com/v3/customers"

headers = {
    "accept": "application/json",
    "access_token": ASAAS_API_KEY
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.json())
