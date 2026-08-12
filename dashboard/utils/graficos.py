# utils/graficos.py

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.decomposition import PCA


def hist_renda(df):

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.histplot(
        data=df,
        x="renda",
        bins=30,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribuição de Renda")
    ax.set_xlabel("Renda")
    ax.set_ylabel("Quantidade")

    return fig


def hist_idade(df):

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.histplot(
        data=df,
        x="idade",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribuição de Idade")
    ax.set_xlabel("Idade")
    ax.set_ylabel("Quantidade")

    return fig


def produtos_mais_comprados(df):

    produtos = {
        "Vinhos": df["gasto_vinhos"].sum(),
        "Carnes": df["gasto_carnes"].sum(),
        "Frutas": df["gasto_frutas"].sum(),
        "Peixes": df["gasto_peixes"].sum(),
        "Doces": df["gasto_doces"].sum(),
        "Ouro": df["gasto_ouro"].sum()
    }

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        produtos.keys(),
        produtos.values()
    )

    ax.set_title("Produtos Mais Comprados")
    ax.set_ylabel("Valor Total")

    return fig


def grafico_aceitacao_campanhas(df):

    campanhas = {
        "Campanha 1": df["aceitou_campanha_1"].sum(),
        "Campanha 2": df["aceitou_campanha_2"].sum(),
        "Campanha 3": df["aceitou_campanha_3"].sum(),
        "Campanha 4": df["aceitou_campanha_4"].sum(),
        "Campanha 5": df["aceitou_campanha_5"].sum(),
        "Última Campanha": df["aceitou_ultima_campanha"].sum()
    }

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        campanhas.keys(),
        campanhas.values(),
        color="steelblue",
        edgecolor="black"
    )

    ax.set_title("Aceitação das Campanhas")
    ax.set_ylabel("Quantidade de Clientes")

    plt.xticks(rotation=45)

    return fig


def quantidade_cluster(clientes_cluster):
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        clientes_cluster.index,
        clientes_cluster.values
    )

    ax.set_title("Quantidade de Clientes por Cluster")
    ax.set_ylabel("Clientes")

    return fig


def grafico_pca(df_pca):

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.scatterplot(
        data=df_pca,
        x="PC1",
        y="PC2",
        hue="cluster",
        ax=ax
    )

    ax.set_title("Clusters projetados em duas dimensões")
    ax.set_xlabel("Componente Principal 1")
    ax.set_ylabel("Componente Principal 2")

    return fig


def comparacao_clusters(comparacao):
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.barplot(
        data=comparacao,
        x="cluster",
        y="valor",
        hue="variavel",
        ax=ax
    )

    ax.set_title("Comparação entre Clusters")
    ax.set_xlabel("Cluster")
    ax.set_ylabel("Valor")

    return fig


def perfil_financeiro_cluster(df_cluster):

    valores = {
        "Renda Média": df_cluster["renda"].mean(),
        "Gasto Total Médio": df_cluster["gasto_total"].mean(),
        "Ticket Médio": df_cluster["ticket_medio"].mean()
    }

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    for ax, (nome, valor) in zip(axes, valores.items()):
        ax.bar([nome], [valor])
        ax.set_title(nome)
        ax.set_ylabel("Valor (R$)")
        ax.tick_params(axis="x", rotation=30)

        # Valor em cima da barra
        ax.text(
            0,
            valor,
            f"R$ {valor:,.0f}",
            ha="center",
            va="bottom"
        )

    fig.suptitle("Perfil Financeiro", fontsize=16)

    plt.tight_layout()

    return fig


def perfil_familiar_cluster(df_cluster):

    valores = {
        "Idade Média": df_cluster["idade"].mean(),
        "Filhos por Cliente": df_cluster["total_filhos"].mean()
    }

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    for ax, (nome, valor) in zip(axes, valores.items()):
        ax.bar([nome], [valor])
        ax.set_title(nome)
        ax.set_ylabel("Média")

        ax.text(
            0,
            valor,
            f"{valor:.1f}",
            ha="center",
            va="bottom"
        )

    fig.suptitle("Perfil Familiar", fontsize=16)

    plt.tight_layout()

    return fig


def canais_compra_cluster(df_cluster):

    canais = {
        "Site": df_cluster["compras_site"].mean(),
        "Catálogo": df_cluster["compras_catalogo"].mean(),
        "Loja": df_cluster["compras_loja"].mean()
    }

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.barh(
        list(canais.keys()),
        list(canais.values()),
        edgecolor="black"
    )

    ax.set_title("Canais de Compra")
    ax.set_xlabel("Média de Compras")

    return fig


def produtos_cluster(df_cluster):

    produtos = {
        "Vinhos": df_cluster["gasto_vinhos"].mean(),
        "Carnes": df_cluster["gasto_carnes"].mean(),
        "Frutas": df_cluster["gasto_frutas"].mean(),
        "Peixes": df_cluster["gasto_peixes"].mean(),
        "Doces": df_cluster["gasto_doces"].mean(),
        "Ouro": df_cluster["gasto_ouro"].mean()
    }

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.barh(
        list(produtos.keys()),
        list(produtos.values()),
        edgecolor="black"
    )

    ax.set_title("Gastos por Categoria de Produto")
    ax.set_xlabel("Gasto Médio")

    return fig


def love_plot(balance):
    """
    Cria um Love Plot mostrando o SMD absoluto
    antes e depois do matching.
    """

    fig, ax = plt.subplots(figsize=(10, 7))

    balance_plot = balance.sort_values("abs_smd_antes")

    y = range(len(balance_plot))

    ax.scatter(
        balance_plot["abs_smd_antes"],
        y,
        label="Antes do matching",
        s=70
    )

    ax.scatter(
        balance_plot["abs_smd_depois"],
        y,
        label="Depois do matching",
        s=70
    )

    ax.axvline(
        0.10,
        linestyle="--",
        label="Limite SMD = 0,10"
    )

    ax.set_yticks(list(y))
    ax.set_yticklabels(balance_plot["variavel"])

    ax.set_xlabel("SMD absoluto")
    ax.set_ylabel("Covariável")

    ax.set_title("Balanceamento das Covariáveis — Love Plot")

    ax.legend()

    plt.tight_layout()

    return fig
