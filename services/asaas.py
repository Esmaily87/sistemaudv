# Cliente da API

import requests
import os
from dotenv import load_dotenv

load_dotenv()

ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")
BASE_URL = "https://api-sandbox.asaas.com/v3"

HEADERS = {
    "accept": "application/json",
    "content-type": "application/json",
    "access_token": ASAAS_API_KEY
}

def criar_boleto(customer_id, valor, vencimento, descricao):
    payload = {
        "customer": customer_id,
        "billingType": "BOLETO",
        "value": float(valor),
        "dueDate": vencimento,
        "description": descricao
    }

    response = requests.post(
        f"{BASE_URL}/payments",
        headers=HEADERS,
        json=payload
    )



    return response.json(), response.status_code

def criar_cliente(data: dict):
    response = requests.post(
        f"{BASE_URL}/customers",
        headers=HEADERS,
        json=data
    )
    return response

def listar_socios(limit=200):
    response = requests.get(
        f"{BASE_URL}/customers",
        headers=HEADERS,
        params={"limit": 100}
    )
    return response.json().get("data", [])

def atualizar_socio(customer_id, data: dict):
    response = requests.post(
        f"{BASE_URL}/customers/{customer_id}",
        headers=HEADERS,
        json=data
    )
    return response

def listar_boletos(limit=100, offset=0):
    response = requests.get(
        f"{BASE_URL}/payments",
        headers=HEADERS,
        params={"limit": limit, "offset": offset}
    )
    return response.json()

def buscar_cliente_por_cpf(cpf):
    response = requests.get(
        f"{BASE_URL}/customers",
        headers=HEADERS,
        params={"cpfCnpj": cpf}
    )
    data = response.json().get("data", [])
    return data[0] if data else None
