"""Descrição das ferramentas enviadas ao modelo e execução pelo nome."""
import metrics

FILTROS = {
    "categoria": {"type": "string", "description": "Categoria do produto, ex.: Casa. Omita para todas."},
    "data_inicio": {"type": "string", "description": "Data inicial AAAA-MM-DD, inclusive. Opcional."},
    "data_fim": {"type": "string", "description": "Data final AAAA-MM-DD, inclusive. Opcional."},
}

DESCRICOES = {
    "receita_total": "Receita total (R$) dos pedidos concluídos.",
    "total_pedidos": "Quantidade de pedidos concluídos.",
    "ticket_medio": "Valor médio por PEDIDO concluído (R$).",
    "clientes_unicos": "Quantidade de clientes distintos com pedido concluído.",
    "receita_media_por_cliente": "Receita média por CLIENTE (R$), não por pedido.",
    "taxa_cancelamento": "Percentual de pedidos cancelados sobre todos os pedidos.",
    "receita_por_mes": "Receita de cada mês; use para evolução ou melhor/pior mês.",
    "top_cidades": "Cidades que mais vendem, por receita.",
}


def _esquema(nome, descricao):
    propriedades = dict(FILTROS)
    if nome == "top_cidades":
        propriedades["limite"] = {"type": "integer", "description": "Quantas cidades. Padrão 5."}
    return {"type": "function", "function": {
        "name": nome,
        "description": descricao,
        "parameters": {"type": "object", "properties": propriedades, "required": []},
    }}


TOOLS = [_esquema(nome, texto) for nome, texto in DESCRICOES.items()]


def executar(nome, argumentos, df):
    if nome not in DESCRICOES:
        return {"erro": f"Ferramenta desconhecida: {nome}"}
    try:
        return {"resultado": getattr(metrics, nome)(df, **(argumentos or {}))}
    except (ValueError, TypeError) as erro:
        return {"erro": str(erro)}
