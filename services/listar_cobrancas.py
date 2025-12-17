import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

ASAAS_API_KEY = os.getenv("ASAAS_API_KEY")
BASE_URL = "https://api-sandbox.asaas.com/v3/payments"

HEADERS = {
    "accept": "application/json",
    "access_token": ASAAS_API_KEY
}

def listar_cobrancas(
    status=None,
    customer=None,
    start_date=None,
    end_date=None,
    limit=100
):
    """
    Lista todas as cobranças do Asaas com paginação automática
    e filtros opcionais.
    """

    offset = 0
    todas_cobrancas = []

    while True:
        params = {
            "limit": limit,
            "offset": offset
        }

        # Filtros opcionais
        if status:
            params["status"] = status
        if customer:
            params["customer"] = customer
        if start_date:
            params["createdDate[ge]"] = start_date
        if end_date:
            params["createdDate[le]"] = end_date

        response = requests.get(BASE_URL, headers=HEADERS, params=params)

        if response.status_code != 200:
            raise Exception(
                f"Erro na API Asaas: {response.status_code} - {response.text}"
            )

        data = response.json()
        cobrancas = data.get("data", [])

        todas_cobrancas.extend(cobrancas)

        if not data.get("hasMore"):
            break

        offset += limit

    return todas_cobrancas


def exportar_para_csv(cobrancas, nome_arquivo="cobrancas.csv"):
    """
    Exporta cobranças para CSV
    """
    if not cobrancas:
        print("Nenhuma cobrança encontrada.")
        return

    df = pd.DataFrame(cobrancas)
    df.to_csv(nome_arquivo, index=False, encoding="utf-8")
    print(f"Arquivo '{nome_arquivo}' gerado com sucesso!")


if __name__ == "__main__":
    cobrancas = listar_cobrancas(
        status="",            # Ex: PENDING, RECEIVED, OVERDUE
        start_date="2024-01-01",       # YYYY-MM-DD
        end_date="2024-12-31",
        customer=None                 # ID do cliente (opcional)
    )

    exportar_para_csv(cobrancas)
