import json

import pandas as pd

import metrics
from agent import responder
from prepare import carregar, limpar


def exemplo():
    return limpar(pd.DataFrame({
        "order_id": [1, 2, 3, 1],
        "order_date": ["2026-01-05", "2026-02-10", "2026-02-11", "2026-01-05"],
        "customer_id": ["A", "A", "B", "A"],
        "city": ["X", "Y", "X", "X"],
        "category": ["Casa", "Moda", "Casa", "Casa"],
        "product": ["p", "q", "p", "p"],
        "quantity": [2, 1, 1, 2],
        "unit_price": [10.5, 30.0, 10.5, 10.5],
        "status": [" Concluído", "concluido", "CANCELADO", "concluído"],
    }))


def test_metricas():
    df = exemplo()
    assert len(df) == 3
    assert metrics.receita_total(df) == 51.0
    assert metrics.total_pedidos(df) == 2
    assert metrics.ticket_medio(df) == 25.5
    assert metrics.receita_media_por_cliente(df) == 51.0
    assert metrics.taxa_cancelamento(df) == 33.33
    assert metrics.receita_total(df, data_inicio="2026-02-01") == 30.0


def test_csv_ida_e_volta(tmp_path):
    caminho = tmp_path / "c.csv"
    exemplo().to_csv(caminho, sep=";", decimal=",", index=False)
    assert metrics.receita_total(carregar(caminho)) == 51.0


def test_agente_executa_ferramenta():
    def modelo_falso(mensagens):
        if mensagens[-1]["role"] == "tool":
            return {"content": mensagens[-1]["content"]}
        return {"role": "assistant", "tool_calls": [{"id": "1", "function": {
            "name": "receita_total", "arguments": json.dumps({"categoria": "casa"})}}]}

    texto, chamadas = responder("receita de casa?", exemplo(), modelo=modelo_falso)
    assert chamadas[0]["resultado"] == 21.0
    assert "21.0" in texto
