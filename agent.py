"""Conversa com o OpenRouter: o modelo escolhe a ferramenta, o Python executa."""
import json
import os

import requests
from dotenv import load_dotenv

from tools import TOOLS, executar

URL = "https://openrouter.ai/api/v1/chat/completions"


def chamar_modelo(mensagens):
    load_dotenv()
    chave = os.getenv("OPENROUTER_API_KEY")
    if not chave:
        raise RuntimeError("Defina OPENROUTER_API_KEY no arquivo .env.")
    resposta = requests.post(
        URL,
        headers={"Authorization": f"Bearer {chave}"},
        json={"model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
              "messages": mensagens, "tools": TOOLS},
        timeout=90,
    )
    resposta.raise_for_status()
    dados = resposta.json()
    if "choices" not in dados:
        raise RuntimeError(f"Resposta inesperada do OpenRouter: {dados.get('error', dados)}")
    return dados["choices"][0]["message"]


def responder(pergunta, df, modelo=chamar_modelo):
    """Devolve (texto, chamadas feitas)."""
    inicio, fim = df["order_date"].min().date(), df["order_date"].max().date()
    mensagens = [
        {"role": "system", "content": (
            "Você é um analista de vendas. Responda em português. Use somente números "
            "retornados pelas ferramentas e não faça contas por conta própria. Se nenhuma "
            f"ferramenta responder à pergunta, diga isso. Os dados vão de {inicio} a {fim}.")},
        {"role": "user", "content": pergunta},
    ]
    chamadas = []
    for _ in range(5):
        msg = modelo(mensagens)
        pedidos = msg.get("tool_calls")
        if not pedidos:
            if not chamadas:
                return ("O modelo respondeu sem consultar os dados. Tente reformular "
                        "a pergunta.", chamadas)
            return msg.get("content") or "O modelo não retornou texto.", chamadas
        mensagens.append(msg)
        for pedido in pedidos:
            nome = pedido["function"]["name"]
            try:
                args = json.loads(pedido["function"].get("arguments") or "{}")
                saida = executar(nome, args, df)
            except json.JSONDecodeError:
                args, saida = {}, {"erro": "Argumentos não são um JSON válido."}
            chamadas.append({"ferramenta": nome, "argumentos": args, **saida})
            mensagens.append({"role": "tool", "tool_call_id": pedido["id"],
                              "content": json.dumps(saida, ensure_ascii=False)})
    return "Não consegui concluir a resposta. Tente novamente.", chamadas
