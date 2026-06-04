import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Configuração da página
st.set_page_config(page_title="Dashboard - Malharia Infantil", layout="wide")
st.title("📊 Visão de Dados na Indústria - Malharia Infantil")

# 1. Geração de Dados Sintéticos (Mock Data)
np.random.seed(42)
datas = pd.date_range(start="2026-06-01", periods=30)
setores = ["Corte", "Estamparia", "Costura", "Revisão"]

dados = []
for data in datas:
    for setor in setores:
        meta = np.random.randint(1200, 1500)
        aprovadas = int(meta * np.random.uniform(0.85, 1.05))
        
        # Simulando o problema da estamparia
        if setor == "Estamparia":
            segunda_qualidade = int(aprovadas * np.random.uniform(0.04, 0.08))
            retrabalho = 0
        elif setor == "Costura":
            segunda_qualidade = int(aprovadas * np.random.uniform(0.01, 0.03))
            retrabalho = int(aprovadas * np.random.uniform(0.05, 0.10))
        else:
            segunda_qualidade = int(aprovadas * np.random.uniform(0.0, 0.02))
            retrabalho = 0
            
        desperdicio = round(np.random.uniform(10.0, 25.0), 2) if setor == "Corte" else 0.0
        
        dados.append([data, setor, aprovadas, segunda_qualidade, retrabalho, meta, desperdicio])

df = pd.DataFrame(dados, columns=["Data", "Setor", "Aprovadas", "Segunda_Qualidade", "Retrabalho", "Meta", "Desperdicio_Kg"])

# 2. Layout em Colunas para os KPIs
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

df_estamparia = df[df["Setor"] == "Estamparia"]
taxa_seg_qualidade = (df_estamparia["Segunda_Qualidade"].sum() / df_estamparia["Aprovadas"].sum()) * 100

df_costura = df[df["Setor"] == "Costura"]
taxa_retrabalho = (df_costura["Retrabalho"].sum() / df_costura["Aprovadas"].sum()) * 100

total_desperdicio = df["Desperdicio_Kg"].sum()
total_produzido = df["Aprovadas"].sum()

kpi1.metric("Taxa 2ª Qualidade (Estamparia)", f"{taxa_seg_qualidade:.2f}%")
kpi2.metric("Índice Retrabalho (Costura)", f"{taxa_retrabalho:.2f}%")
kpi3.metric("Desperdício Malha (Corte)", f"{total_desperdicio:.1f} Kg")
kpi4.metric("Total de Peças Aprovadas", f"{total_produzido:,}")

st.divider()

# 3. Gráficos Interativos (Plotly)
col1, col2 = st.columns(2)

with col1:
    st.subheader("Produção vs Meta (Últimos 30 dias)")
    df_agrupado = df.groupby("Data")[["Aprovadas", "Meta"]].sum().reset_index()
    fig1 = px.line(df_agrupado, x="Data", y=["Aprovadas", "Meta"], markers=True, title="Evolução Diária da Produção Geral")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Volume de Segunda Qualidade por Setor")
    fig2 = px.bar(df, x="Setor", y="Segunda_Qualidade", color="Setor", title="Impacto de Defeitos Irreversíveis")
    st.plotly_chart(fig2, use_container_width=True)