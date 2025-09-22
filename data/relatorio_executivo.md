
# Relatório Executivo — Segmentação de Clientes

**Data**: 2025-09-21 22:54

## Sumário Executivo
Principais descobertas:
- **Champions**: 902 clientes • 5660235.18 em faturamento (63.5%) • frequência média 11.55 • ticket médio 458.18
- **Regulars**: 1529 clientes • 1321800.85 em faturamento (14.8%) • frequência média 1.97 • ticket médio 515.20
- **Loyal Customers**: 568 clientes • 1232121.01 em faturamento (13.8%) • frequência média 5.78 • ticket médio 350.27

**Top 3 recomendações:**
1. Campanhas de retenção para *Loyal/Champions* (benefícios VIP, cross-sell).
2. Programas de reativação para *At Risk/Lost* (ofertas limitadas, win-back).
3. Acelerar *onboarding* e *first-to-second purchase* para *New Customers* (cupom 2ª compra, automações de CRM).

## Metodologia
- Métricas: Silhouette, Davies-Bouldin, Calinski-Harabasz; redução com PCA (≥80% de variância).
- Algoritmo final: **kmeans** com **2** clusters (silhouette=0.986).
- Tratamento de outliers com RobustScaler; ruídos com DBSCAN quando aplicável.

## Resultados e Insights
- Distribuição de clientes por cluster e participação no faturamento em `outputs/` (gráficos e CSV).
- Perfis por segmento com *Recency, Frequency, Monetary, AvgDaysBetweenOrders, AvgTicket*.
- Oportunidades: aumentar share-of-wallet nos segmentos de maior ticket; reduzir tempo entre compras nos segmentos com *Recency* elevado.

## Artefatos
- `outputs/segmentos.csv`
- `outputs/segmentos_nomeados.csv`
- `outputs/resultados_modelagem.csv`
- `outputs/pca_2d.html`, `outputs/pca_3d.html`
- `outputs/radar_clusters.html`, `outputs/heatmap_clusters.png`
- Gráficos de distribuição por segmento
