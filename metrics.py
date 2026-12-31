"""Uma função por pergunta de negócio. O Python calcula; a IA só explica."""
import pandas as pd


def filtrar(df, categoria=None, data_inicio=None, data_fim=None):
    if categoria:
        validas = {c.lower(): c for c in df["category"].unique()}
        if categoria.lower() not in validas:
            raise ValueError(f"Categoria inexistente. Use uma de: {sorted(validas.values())}")
        df = df[df["category"] == validas[categoria.lower()]]
    if data_inicio:
        df = df[df["order_date"] >= pd.to_datetime(data_inicio)]
    if data_fim:
        df = df[df["order_date"] <= pd.to_datetime(data_fim)]
    return df


def _concluidos(df, **filtros):
    df = filtrar(df, **filtros)
    return df[df["status"] == "concluído"]


def receita_total(df, **filtros):
    return round(float(_concluidos(df, **filtros)["revenue"].sum()), 2)


def total_pedidos(df, **filtros):
    return int(_concluidos(df, **filtros)["order_id"].nunique())


def ticket_medio(df, **filtros):
    pedidos = total_pedidos(df, **filtros)
    return round(receita_total(df, **filtros) / pedidos, 2) if pedidos else 0.0


def clientes_unicos(df, **filtros):
    return int(_concluidos(df, **filtros)["customer_id"].nunique())


def receita_media_por_cliente(df, **filtros):
    clientes = clientes_unicos(df, **filtros)
    return round(receita_total(df, **filtros) / clientes, 2) if clientes else 0.0


def taxa_cancelamento(df, **filtros):
    """Percentual de pedidos cancelados sobre TODOS os pedidos."""
    df = filtrar(df, **filtros)
    total = df["order_id"].nunique()
    cancelados = df.loc[df["status"] == "cancelado", "order_id"].nunique()
    return round(100 * cancelados / total, 2) if total else 0.0


def receita_por_mes(df, **filtros):
    c = _concluidos(df, **filtros)
    serie = c.groupby(c["order_date"].dt.strftime("%Y-%m"))["revenue"].sum().round(2)
    return {mes: float(v) for mes, v in serie.items()}


def top_cidades(df, limite=5, **filtros):
    serie = _concluidos(df, **filtros).groupby("city")["revenue"].sum().nlargest(int(limite))
    return {cidade: round(float(v), 2) for cidade, v in serie.items()}
