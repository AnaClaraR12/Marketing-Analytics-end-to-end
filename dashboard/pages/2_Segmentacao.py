import streamlit as st
import pandas as pd

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from utils.branding import mostrar_logo
from utils.load_data import carregar_cluster

from utils.graficos import (
    quantidade_cluster,
    grafico_pca,
    comparacao_clusters
)


# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Segmentação",
    layout="wide"
)

mostrar_logo()

st.title("📊 Segmentação dos Clientes")


# =========================
# CARREGAMENTO DOS DADOS
# =========================

df = carregar_cluster()


# =========================
# QUANTIDADE DE CLIENTES
# =========================

clientes_cluster = (
    df["cluster"]
    .value_counts()
    .sort_values(ascending=False)
)


# =========================
# PCA
# =========================

features = [
    "renda",
    "idade",
    "gasto_total",
    "ticket_medio",
    "total_filhos",
    "recencia"
]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(df[features])

pca = PCA(n_components=2)

componentes = pca.fit_transform(X_scaled)

df_pca = pd.DataFrame(
    componentes,
    columns=["PC1", "PC2"]
)

df_pca["cluster"] = df["cluster"].values


# =========================
# COMPARAÇÃO DOS CLUSTERS
# =========================

comparacao = (
    df.groupby("cluster")[
        ["renda", "idade", "total_filhos"]
    ]
    .mean()
)

# Normalização para permitir comparar
# variáveis com escalas diferentes
scaler = MinMaxScaler()

comparacao[:] = scaler.fit_transform(comparacao)

comparacao = comparacao.reset_index()

comparacao = comparacao.melt(
    id_vars="cluster",
    var_name="variavel",
    value_name="valor"
)


# =========================
# GRÁFICOS PRINCIPAIS
# =========================

col1, col2 = st.columns(2)


with col1:

    st.subheader("Quantidade de Clientes por Cluster")

    fig = quantidade_cluster(clientes_cluster)

    st.pyplot(fig)


with col2:

    st.subheader("Visualização dos Clusters — PCA")

    fig = grafico_pca(df_pca)

    st.pyplot(fig)


# =========================
# COMPARAÇÃO DOS CLUSTERS
# =========================

st.subheader("Comparação entre Clusters")

fig = comparacao_clusters(comparacao)

st.pyplot(fig)


# =========================
# DESCRIÇÃO DOS SEGMENTOS
# =========================

st.subheader("Perfil dos Segmentos")

col1, col2 = st.columns(2)


with col1:

    st.markdown("""
    ### 🟢 Clientes Premium

    - Maior renda média
    - Maior gasto total
    - Maior ticket médio
    - Forte utilização do catálogo

    ### 🔵 Clientes Consolidados

    - Segunda maior renda média
    - Gasto e ticket intermediários
    - Alto volume de compras
    - Maior utilização do canal site
    """)


with col2:

    st.markdown("""
    ### 🟡 Clientes Econômicos Ativos

    - Baixa renda média
    - Baixo gasto e ticket
    - Compras mais recentes
    - Maior participação relativa nas campanhas entre os clusters de menor gasto

    ### 🔴 Clientes de Baixo Engajamento

    - Baixa renda média
    - Baixo gasto e ticket
    - Maior recência
    - Baixa aceitação de campanhas
    - Baixo volume de compras
    """)


# =========================
# VARIÂNCIA EXPLICADA PELO PCA
# =========================

st.caption(
    f"PC1 explica {pca.explained_variance_ratio_[0] * 100:.1f}% "
    f"da variância e PC2 explica "
    f"{pca.explained_variance_ratio_[1] * 100:.1f}%."
)
