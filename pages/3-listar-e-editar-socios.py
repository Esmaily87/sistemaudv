import streamlit as st
import pandas as pd
from services.asaas import listar_socios, atualizar_socio

st.set_page_config(
    page_title="Sócios",
    layout="wide"
)

st.title("📋 Sócios Cadastrados")

# Buscar sócios
with st.spinner("Carregando sócios..."):
    socios = listar_socios()


if not socios:
    st.info("Nenhum sócio encontrado.")
    st.stop()

# Converte para DataFrame
df = pd.DataFrame(socios)

# Campos que você quer editar
campos_editaveis = [
    "name",
    "email",
    "phone",
    "cpfCnpj"
]

df_edit = df[["id"] + campos_editaveis]

st.caption("Edite os dados e clique em salvar")

edited_df = st.data_editor(
    df_edit,
    num_rows="fixed",
    width="stretch"
)

if st.button("💾 Salvar alterações"):
    erros = []

    for _, row in edited_df.iterrows():
        payload = {
            campo: row[campo]
            for campo in campos_editaveis
            if row[campo] != df_edit.loc[
                df_edit["id"] == row["id"], campo
            ].values[0]
        }

        if payload:
            response = atualizar_socio(row["id"], payload)

            if response.status_code not in (200, 201):
                erros.append({
                    "id": row["id"],
                    "erro": response.json()
                })

    if erros:
        st.error("Algumas alterações falharam")
        st.json(erros)
    else:
        st.success("✅ Sócios atualizados com sucesso!")
