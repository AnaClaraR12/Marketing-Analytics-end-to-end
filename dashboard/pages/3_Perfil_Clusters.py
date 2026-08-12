import streamlit as st

from utils.load_data import carregar_cluster
from utils.branding import mostrar_logo
from utils.graficos import (
    canais_compra_cluster,
    produtos_cluster
)


# ============================================================
# CONFIGURAÇÃO
# ============================================================

st.set_page_config(
    page_title="Perfil dos Clusters",
    layout="wide"
)

st.title("📊 Perfil do Cluster")

mostrar_logo()


# ============================================================
# CARREGAMENTO
# ============================================================

df = carregar_cluster()


# ============================================================
# SELEÇÃO DO CLUSTER
# ============================================================

clusters_disponiveis = (
    df["cluster"]
    .dropna()
    .unique()
    .tolist()
)

cluster_selecionado = st.selectbox(
    "Selecione o segmento:",
    clusters_disponiveis
)


# ============================================================
# FILTRO
# ============================================================

df_cluster = df[
    df["cluster"] == cluster_selecionado
].copy()


# ============================================================
# TÍTULO
# ============================================================

st.header(cluster_selecionado)

st.write(
    f"Perfil de {len(df_cluster):,} clientes."
)


# ============================================================
# PERFIL FINANCEIRO
# ============================================================

st.subheader("💰 Perfil Financeiro")

renda_media = df_cluster["renda"].mean()

gasto_medio = df_cluster["gasto_total"].mean()

ticket_medio = df_cluster["ticket_medio"].mean()


col1, col2, col3 = st.columns(3)


col1.metric(
    "Renda Média",
    f"R$ {renda_media:,.2f}"
)

col2.metric(
    "Gasto Médio",
    f"R$ {gasto_medio:,.2f}"
)

col3.metric(
    "Ticket Médio",
    f"R$ {ticket_medio:,.2f}"
)


# ============================================================
# PERFIL FAMILIAR
# ============================================================

st.subheader("👨‍👩‍👧 Perfil Familiar")

idade_media = df_cluster["idade"].mean()

filhos_medio = df_cluster["total_filhos"].mean()


col1, col2 = st.columns(2)


col1.metric(
    "Idade Média",
    f"{idade_media:.1f} anos"
)

col2.metric(
    "Filhos por Cliente",
    f"{filhos_medio:.2f}"
)


# ============================================================
# CANAIS DE COMPRA
# ============================================================

st.subheader("🛒 Canais de Compra")

fig = canais_compra_cluster(df_cluster)

st.pyplot(fig)


# ============================================================
# PRODUTOS
# ============================================================

st.subheader("🍷 Produtos")

fig = produtos_cluster(df_cluster)

st.pyplot(fig)
