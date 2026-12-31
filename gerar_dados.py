"""Gera data/sales.csv: base FICTÍCIA, com sujeira proposital para o tratamento."""
import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)

PRODUTOS = {
    "Eletrônicos": [("Fone Bluetooth", 149.9), ("Mouse sem fio", 79.9), ("Teclado", 119.9)],
    "Casa": [("Luminária", 89.9), ("Jogo de panelas", 259.9), ("Cafeteira", 199.9)],
    "Moda": [("Camiseta", 49.9), ("Tênis", 229.9), ("Mochila", 139.9)],
}
CIDADES = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba",
           "Porto Alegre", "Recife", "Salvador", "Fortaleza"]
STATUS = ["Concluído", "concluido", " CONCLUÍDO ", "Cancelado", "cancelado", "Pendente"]
PESOS = [60, 12, 8, 8, 4, 8]

linhas = []
for i in range(1, 1201):
    categoria = random.choice(list(PRODUTOS))
    produto, preco = random.choice(PRODUTOS[categoria])
    linhas.append({
        "order_id": i,
        "order_date": date(2026, 1, 1) + timedelta(days=random.randrange(365)),
        "customer_id": f"C{random.randrange(1, 301):03d}",
        "city": random.choice(CIDADES),
        "category": categoria,
        "product": produto,
        "quantity": random.randint(1, 4),
        "unit_price": preco,
        "status": random.choices(STATUS, PESOS)[0],
    })

linhas += random.sample(linhas, 25)  # duplicados propositais
pd.DataFrame(linhas).to_csv("data/sales.csv", index=False)
