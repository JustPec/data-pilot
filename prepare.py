"""Limpa data/sales.csv e gera data/sales_clean.csv."""
import unicodedata

import pandas as pd

BRUTO = "data/sales.csv"
LIMPO = "data/sales_clean.csv"
STATUS_VALIDOS = {"concluido": "concluído", "cancelado": "cancelado", "pendente": "pendente"}


def normalizar_status(texto):
    sem_acento = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode()
    chave = sem_acento.strip().lower()
    if chave not in STATUS_VALIDOS:
        raise ValueError(f"Status desconhecido: {texto!r}")
    return STATUS_VALIDOS[chave]


def limpar(df):
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["status"] = df["status"].map(normalizar_status)
    df = df.drop_duplicates()
    df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)
    return df


def carregar(caminho=LIMPO):
    return pd.read_csv(caminho, sep=";", decimal=",", parse_dates=["order_date"])


if __name__ == "__main__":
    limpo = limpar(pd.read_csv(BRUTO))
    limpo.to_csv(LIMPO, sep=";", decimal=",", index=False, date_format="%Y-%m-%d")
    print(f"{len(limpo)} linhas salvas em {LIMPO}")
