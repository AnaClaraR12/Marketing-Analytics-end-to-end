import streamlit as st
import pandas as pd

from utils.load_data import (
    carregar_cluster,
    carregar_match,
    carregar_balanceamento
)

from utils.graficos import love_plot
from utils.branding import mostrar_logo


# ============================================================
# CONFIGURAÇÃO
# ============================================================

st.set_page_config(
    page_title="Inferência Causal",
    layout="wide"
)

st.title("📈 Inferência Causal")

mostrar_logo()


# ============================================================
# CARREGAMENTO DOS DADOS
# ============================================================

df = carregar_cluster()
df_match = carregar_match()
balance = carregar_balanceamento()


# ============================================================
# PERGUNTA DA ANÁLISE
# ============================================================

st.markdown(
    """
    ### A aceitação da última campanha aumentou os gastos dos clientes?

    Para responder a essa pergunta, comparamos clientes que aceitaram
    a última campanha com clientes semelhantes que não aceitaram,
    utilizando Propensity Score Matching (PSM).
    """
)


# ============================================================
# ANTES DO MATCHING
# ============================================================

st.subheader("1️⃣ Antes do Matching")

gasto_antes = (
    df
    .groupby("aceitou_ultima_campanha")["gasto_total"]
    .mean()
)

gasto_tratado_antes = gasto_antes.loc[1]
gasto_controle_antes = gasto_antes.loc[0]

tabela_antes = pd.DataFrame({
    "Grupo": [
        "Aceitou a campanha",
        "Não aceitou a campanha"
    ],
    "Gasto Médio": [
        gasto_tratado_antes,
        gasto_controle_antes
    ]
})

tabela_antes["Gasto Médio"] = tabela_antes["Gasto Médio"].map(
    lambda x: f"R$ {x:,.2f}"
)

st.dataframe(
    tabela_antes,
    hide_index=True,
    use_container_width=True
)


# ============================================================
# BALANCEAMENTO
# ============================================================

st.subheader("2️⃣ Balanceamento das Covariáveis")

st.markdown(
    """
    O Propensity Score Matching busca tornar os grupos tratado e
    controle mais comparáveis. O Love Plot mostra o balanceamento
    das covariáveis antes e depois do matching.
    """
)

fig = love_plot(balance)

st.pyplot(fig)


# ============================================================
# DEPOIS DO MATCHING
# ============================================================

st.subheader("3️⃣ Depois do Matching")

gasto_depois = (
    df_match
    .groupby("tratamento")["gasto_total"]
    .mean()
)

gasto_tratado_depois = gasto_depois.loc[1]
gasto_controle_depois = gasto_depois.loc[0]

tabela_depois = pd.DataFrame({
    "Grupo": [
        "Aceitou a campanha",
        "Não aceitou a campanha"
    ],
    "Gasto Médio": [
        gasto_tratado_depois,
        gasto_controle_depois
    ]
})

tabela_depois["Gasto Médio"] = tabela_depois["Gasto Médio"].map(
    lambda x: f"R$ {x:,.2f}"
)

st.dataframe(
    tabela_depois,
    hide_index=True,
    use_container_width=True
)


# ============================================================
# RESULTADO DA INFERÊNCIA
# ============================================================

st.subheader("4️⃣ Resultado da Inferência")

# Valores obtidos no notebook 04_inferencia_causal.ipynb
ATT = -63.11
p_valor = 0.192

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "ATT",
        f"R$ {ATT:,.2f}"
    )

with col2:
    st.metric(
        "P-valor",
        f"{p_valor:.3f}"
    )


# ============================================================
# CONCLUSÃO
# ============================================================

if p_valor < 0.05:

    st.success(
        """
        Foram encontradas evidências estatísticas de efeito da
        aceitação da última campanha sobre o gasto total.
        """
    )

else:

    st.info(
        """
        Não foram encontradas evidências estatísticas de que a
        aceitação da última campanha tenha aumentado o gasto total
        dos clientes.
        """
    )


# ============================================================
# COMPARAÇÃO ENTRE MÉTODOS
# ============================================================

st.subheader("Comparação entre Métodos")

comparacao_metodos = pd.DataFrame({
    "Método": [
        "Regressão Ajustada (OLS/HC3)",
        "PSM com Caliper"
    ],
    "Efeito": [
        46.53,
        -63.11
    ],
    "P-valor": [
        0.036,
        0.192
    ]
})

comparacao_metodos["Efeito"] = comparacao_metodos["Efeito"].map(
    lambda x: f"R$ {x:,.2f}"
)

comparacao_metodos["P-valor"] = comparacao_metodos["P-valor"].map(
    lambda x: f"{x:.3f}"
)

st.dataframe(
    comparacao_metodos,
    hide_index=True,
    use_container_width=True
)


# ============================================================
# INTERPRETAÇÃO DOS MÉTODOS
# ============================================================

st.caption(
    """
    Os resultados dos métodos divergem. A regressão ajustada estima
    um efeito positivo e estatisticamente significativo, enquanto o
    PSM não encontra evidência estatística de efeito. Essa divergência
    indica que não há evidência causal robusta e consistente entre
    os métodos.
    """
)
