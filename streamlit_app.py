
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Segmentação de Clientes", layout="wide")
st.title("Dashboard — Segmentação de Clientes")

OUT_DIR = Path('outputs')
seg_path = OUT_DIR / 'segmentos_nomeados.csv'
pca_path = OUT_DIR / 'pca_projection.csv'

if not seg_path.exists():
    st.warning("Execute o notebook até a geração de 'outputs/segmentos_nomeados.csv'.")
else:
    df = pd.read_csv(seg_path)
    st.sidebar.header("Filtros")
    clusters = sorted(df['cluster'].unique())
    sel_clusters = st.sidebar.multiselect("Clusters", clusters, default=clusters)
    df_f = df[df['cluster'].isin(sel_clusters)].copy()

    # Métricas
    col1, col2, col3 = st.columns(3)
    col1.metric("Clientes", f"{df_f.shape[0]:,}")
    col2.metric("Faturamento total", f"{df_f['Monetary'].sum():,.2f}")
    col3.metric("Ticket médio", f"{(df_f['AvgTicket'].mean() if df_f['AvgTicket'].notna().any() else 0):,.2f}")

    # PCA 2D
    if pca_path.exists():
        pca_df = pd.read_csv(pca_path)
        pca_df['cluster'] = df['cluster'].values
        fig = px.scatter(pca_df, x='PC1', y='PC2', color=pca_df['cluster'].astype(str), title='PCA 2D')
        st.plotly_chart(fig, use_container_width=True)

    # Tabela
    st.subheader("Tabela de clientes (amostra)")
    st.dataframe(df_f.head(1000))

    # Download
    st.download_button("Baixar CSV filtrado", data=df_f.to_csv(index=False).encode('utf-8'), file_name="clientes_segmentados.csv", mime="text/csv")
