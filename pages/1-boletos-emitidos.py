import streamlit as st
import pandas as pd
from services.asaas import listar_boletos, listar_socios

st.set_page_config(
    page_title="Boletos Emitidos",
    layout="wide"
)

st.title("📑 Boletos Emitidos")

# 🔄 Busca clientes
with st.spinner("Carregando sócios..."):
    clientes = listar_socios()



# Cria mapa ID → Nome
mapa_clientes = {
    c["id"]: c["name"] for c in clientes
}

# 🔄 Busca boletos
with st.spinner("Carregando boletos..."):
    boletos_resp = listar_boletos()

boletos = boletos_resp.get("data", [])

if not boletos:
    st.info("Nenhum boleto encontrado.")
    st.stop()

df = pd.DataFrame(boletos)

# Adiciona coluna name a partir do customer
df["name"] = df["customer"].map(mapa_clientes)

# Seleciona colunas finais
df_boletos = df[
    [
        "name",
        "customer",
        "value",
        "status",
        "dueDate",
        "invoiceUrl",
        "bankSlipUrl"
    ]
]

st.dataframe(df_boletos, width="stretch")

if st.button("📥 Gerar CSV"):
    csv = df_boletos.to_csv(index=False)
    st.download_button(
        "Baixar CSV",
        csv,
        "boletos_emitidos.csv",
        "text/csv"
    )