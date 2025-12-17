import streamlit as st
import pandas as pd
from services.asaas import (
    criar_boleto,
    buscar_cliente_por_cpf,
    listar_socios
)

st.set_page_config(page_title="Boletos Asaas", layout="wide")
st.title("📄 Emissão de Boletos")

# ======================================================
# ABAS
# ======================================================
tab_individual, tab_lote = st.tabs(
    ["👤 Emissão individual", "📦 Emissão em lote (CSV)"]
)

# ======================================================
# EMISSÃO INDIVIDUAL
# ======================================================
with tab_individual:
    st.subheader("Emitir boleto individual")

    clientes = listar_socios()

    if not clientes:
        st.warning("Nenhum cliente encontrado no Asaas")
    else:
        clientes_map = {
            f"{c['name']} — {c['cpfCnpj']}": c for c in clientes
        }

        cliente_label = st.selectbox(
            "Selecione o cliente",
            options=list(clientes_map.keys())
        )

        cliente = clientes_map[cliente_label]

        col1, col2 = st.columns(2)

        with col1:
            valor = st.number_input("Valor (R$)", min_value=0.01)
            vencimento = st.date_input("Data de vencimento")

        with col2:
            descricao = st.text_input(
                "Descrição",
                value="Mensalidade"
            )

        if st.button("💳 Emitir boleto individual"):
            with st.spinner("Emitindo boleto..."):
                result, status = criar_boleto(
                    customer_id=cliente["id"],
                    valor=valor,
                    vencimento=str(vencimento),
                    descricao=descricao
                )

            if status in (200, 201):
                st.success("✅ Boleto emitido com sucesso!")
                st.markdown(
                    f"[🔗 Abrir boleto]({result.get('invoiceUrl')})"
                )
            else:
                st.error("❌ Erro ao emitir boleto")
                st.json(result)

# ======================================================
# EMISSÃO EM LOTE
# ======================================================
with tab_lote:
    st.subheader("Emissão de boletos em lote")

    uploaded_file = st.file_uploader(
        "Carregue o CSV para emissão de boletos",
        type=["csv"]
    )

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.dataframe(df, width="stretch")

        if st.button("🚀 Emitir boletos em lote"):
            boletos = []
            erros = []

            for _, row in df.iterrows():
                cpf = (
                    str(row["cpfCnpj"])
                    .replace(".", "")
                    .replace("-", "")
                    .strip()
                )

                cliente = buscar_cliente_por_cpf(cpf)

                if not cliente:
                    erros.append({
                        "cpfCnpj": cpf,
                        "name": row["name"],
                        "erro": "Cliente não encontrado"
                    })
                    continue

                result, status = criar_boleto(
                    customer_id=cliente["id"],
                    valor=row["value"],
                    vencimento=row["dueDate"],
                    descricao=row["description"]
                )

                if status in (200, 201):
                    boletos.append({
                        "name": row["name"],
                        "cpfCnpj": cpf,
                        "payment_id": result.get("id"),
                        "status": result.get("status"),
                        "invoiceUrl": result.get("invoiceUrl")
                    })
                else:
                    erros.append({
                        "cpfCnpj": cpf,
                        "name": row["name"],
                        "erro": result
                    })

            if boletos:
                st.success("✅ Boletos emitidos com sucesso!")
                st.dataframe(pd.DataFrame(boletos), width="stretch")

            if erros:
                st.error("❌ Alguns boletos não foram emitidos")
                st.json(erros)
