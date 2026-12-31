import plotly.express as px
import streamlit as st

import metrics
from agent import responder
from prepare import carregar

st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")


@st.cache_data
def dados():
    return carregar()


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


df = dados()
menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])
st.sidebar.caption("Base de exemplo fictícia.")

if menu == "Painel":
    st.title("📊 Data Pilot")
    escolha = st.selectbox("Categoria", ["Todas"] + sorted(df["category"].unique()))
    f = {"categoria": None if escolha == "Todas" else escolha}

    c1, c2, c3 = st.columns(3)
    c1.metric("Receita total", reais(metrics.receita_total(df, **f)))
    c2.metric("Pedidos concluídos", metrics.total_pedidos(df, **f))
    c3.metric("Ticket médio", reais(metrics.ticket_medio(df, **f)))
    c4, c5, c6 = st.columns(3)
    c4.metric("Clientes únicos", metrics.clientes_unicos(df, **f))
    c5.metric("Receita por cliente", reais(metrics.receita_media_por_cliente(df, **f)))
    c6.metric("Cancelamento", f"{metrics.taxa_cancelamento(df, **f):.2f}%".replace(".", ","))

    mensal = metrics.receita_por_mes(df, **f)
    fig = px.bar(x=list(mensal), y=list(mensal.values()), title="Receita por mês",
                 labels={"x": "Mês", "y": "Receita (R$)"})
    fig.update_xaxes(type="category")
    st.plotly_chart(fig)

    cidades = metrics.top_cidades(df, **f)
    fig = px.bar(x=list(cidades.values()), y=list(cidades), orientation="h",
                 title="Cinco cidades que mais vendem",
                 labels={"x": "Receita (R$)", "y": "Cidade"})
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig)
else:
    st.title("💬 Converse com os dados")
    historico = st.session_state.setdefault("historico", [])
    for autor, texto in historico:
        st.chat_message(autor).write(texto)

    pergunta = st.chat_input("Ex.: qual a receita de Casa no primeiro trimestre?")
    if pergunta:
        st.chat_message("user").write(pergunta)
        try:
            with st.spinner("Consultando..."):
                texto, chamadas = responder(pergunta, df)
        except Exception as erro:
            st.error(f"Não deu para responder agora: {erro}")
        else:
            with st.chat_message("assistant"):
                st.write(texto)
                if chamadas:
                    with st.expander("Cálculos usados"):
                        st.json(chamadas)
            historico += [("user", pergunta), ("assistant", texto)]
