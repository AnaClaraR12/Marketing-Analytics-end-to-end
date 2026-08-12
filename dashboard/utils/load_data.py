from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"


def carregar_cluster():

    df = pd.read_csv(DATA_DIR / "df_cluster.csv")

    df.columns = df.columns.str.strip()

    return df


def carregar_match():

    df = pd.read_csv(DATA_DIR / "df_match.csv")

    df.columns = df.columns.str.strip()

    df = df.rename(columns={
        "gerenciamento": "tratamento",
        "escore de propensão": "propensity_score"
    })

    return df


def carregar_balanceamento():

    df = pd.read_csv(DATA_DIR / "balanceamento.csv")

    return df
