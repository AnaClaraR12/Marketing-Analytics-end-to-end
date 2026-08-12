import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils.load_data import carregar_cluster
from utils.branding import mostrar_logo
from utils.graficos import (
    hist_renda,
    hist_idade,
    produtos_mais_comprados,
    grafico_aceitacao_campanhas
)

st.set_page_config(
    page_title="Visão Geral",
    layout="wide"
)

st.title("📊 Visão Geral dos Clientes")

mostrar_logo()

df = carregar_cluster()

qtd_clientes = len(df)

renda_media = df["renda"].mean()

gasto_medio = df["gasto_total"].mean()

ticket_medio = df["ticket_medio"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Clientes",
    f"{qtd_clientes:,}"
)

col2.metric(
    "Renda Média",
    f"R$ {renda_media:,.2f}"
)

col3.metric(
    "Gasto Médio",
    f"R$ {gasto_medio:,.2f}"
)

col4.metric(
    "Ticket Médio",
    f"R$ {ticket_medio:,.2f}"
)

st.subheader("Distribuições")

col1, col2 = st.columns(2)

with col1:
    fig = hist_renda(df)
    st.pyplot(fig)

with col2:
    fig = hist_idade(df)
    st.pyplot(fig)

st.subheader("Categorias de Produtos")

fig = produtos_mais_comprados(df)

st.pyplot(fig)

st.subheader("📢 Aceitação das Campanhas")

fig = grafico_aceitacao_campanhas(df)

st.pyplot(fig)
