
# Starter — Segmentação de Clientes (RFM + Clustering)

## Passo a passo
1. Crie um ambiente e instale dependências:
   ```
   pip install -r requirements.txt
   ```
2. Coloque os dados em `./data/`:
   - **UCI Online Retail**: `Online Retail.xlsx`
3. Abra o notebook:
   ```
   jupyter notebook notebooks/segmentacao_clientes.ipynb
   ```
4. Na seção **Configuração**, defina `CONFIG['DATASET']` como `'UCI'` ou `'OLIST'`.
5. Execute todas as células. Os resultados aparecerão em `./outputs/`:
   - `segmentos.csv` e `segmentos_nomeados.csv`
   - `resultados_modelagem.csv`
   - `pca_2d.html`, `pca_3d.html`
   - `radar_clusters.html`, `heatmap_clusters.png` e gráficos de distribuição
   - `relatorio_executivo.md`
6. (Opcional) Rode o dashboard:
   ```
   streamlit run streamlit_app.py
   ```

## Observações
- O notebook inclui: K-Means, Agglomerative (ward/complete/average), DBSCAN e **GMM opcional**.
- Métricas: Silhouette, Davies-Bouldin, Calinski-Harabasz e Inércia (para K-Means).
- PCA preservando ≥80% da variância (scatter 2D/3D).
