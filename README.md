# Data Pilot

Painel de vendas em Python que também conversa: você pergunta em português, o modelo escolhe uma função, o Python calcula e a IA explica.

## Dados

`data/sales.csv` é uma base **fictícia**, gerada por `gerar_dados.py` (vendas de 2026), com duplicatas e status escritos de várias formas para exercitar o tratamento. `prepare.py` gera `data/sales_clean.csv` (separador `;`, decimal `,`).

## Instalação e execução

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # coloque sua chave do OpenRouter no .env
python prepare.py
streamlit run app.py
```

Testes: `python -m pytest`

## Ferramentas do modelo

Todas aceitam `categoria`, `data_inicio` e `data_fim`.

| Ferramenta | Responde |
|---|---|
| `receita_total` | Receita dos pedidos concluídos |
| `total_pedidos` | Número de pedidos concluídos |
| `ticket_medio` | Valor médio por pedido |
| `clientes_unicos` | Clientes distintos |
| `receita_media_por_cliente` | Receita média por cliente |
| `taxa_cancelamento` | Cancelados sobre todos os pedidos |
| `receita_por_mes` | Receita mensal |
| `top_cidades` | Cidades que mais vendem (aceita `limite`) |

## Melhorias

- Métrica nova: receita média por cliente.
- Gráfico novo: cinco cidades que mais vendem.
- Ferramentas com filtro por período.
- README e print do painel.

## Painel

![Painel do Data Pilot](prints/painel.png)
![Conversa com os dados](prints/conversa.webp)

## Limitações

O modelo gratuito `openrouter/free` tem limite de uso e uma resposta pode falhar. O texto é escrito pela IA; confira os valores em "Cálculos usados".
