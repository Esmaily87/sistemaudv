import streamlit as st
import pandas as pd
import time
from services.asaas import criar_cliente

st.set_page_config(
    page_title="Cadastro de Sócios",
    layout="wide"
)

st.title("👤 Cadastro de Sócios")

tab_individual, tab_lote = st.tabs(
    ["➕ Cadastro Individual", "📤 Cadastro em Lote (CSV)"]
)

with tab_individual:
    st.subheader("Cadastro individual")

    with st.form("form_individual"):
        name = st.text_input("Nome completo")
        email = st.text_input("E-mail")
        cpf = st.text_input("CPF / CNPJ")
        phone = st.text_input("Telefone (opcional)")

        submit = st.form_submit_button("Cadastrar sócio")

    if submit:
        payload = {
            "name": name,
            "email": email,
            "cpfCnpj": cpf,
            "phone": phone or None
        }

        with st.spinner("Cadastrando sócio..."):
            response = criar_cliente(payload)

        if response.status_code in (200, 201):
            st.success("✅ Sócio cadastrado com sucesso!")
            st.json(response.json())
        else:
            st.error("❌ Erro ao cadastrar sócio")
            st.json(response.json())

with tab_lote:
    st.subheader("Cadastro em lote via CSV")

    uploaded_file = st.file_uploader(
        "Envie o CSV",
        type=["csv"]
    )

    if uploaded_file:
        df = pd.read_csv(uploaded_file, dtype={"cpfCnpj": str})
        st.dataframe(df, width="stretch")

        if st.button("🚀 Cadastrar sócios"):
            resultados = []

            for _, row in df.iterrows():
                payload = {
                    "name": row["name"],
                    "email": row["email"],
                    "cpfCnpj": str(row["cpfCnpj"]),
                    "phone": str(row.get("phone", "")) or None
                }

                with st.spinner(f"Cadastrando {row['name']}"):
                    response = criar_cliente(payload)

                resultados.append({
                    "name": row["name"],
                    "status": response.status_code,
                    "id": response.json().get("id"),
                    "erro": response.json().get("errors")
                })

                time.sleep(0.4)

            st.success("Processo finalizado!")
            st.dataframe(pd.DataFrame(resultados), width="stretch")
