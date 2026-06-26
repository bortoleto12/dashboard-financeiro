# Dashboard Financeiro — Análise de Captação 2024

Dashboard interativo desenvolvido no Power BI com dados gerados via Python,
simulando movimentações financeiras de uma gestora de investimentos.

## Visuais
- **Captação por Produto** — comparativo entre Fundo A, Fundo B, Ação C e ETF D
- **Evolução de Captação 2024** — série temporal de jan a dez/2024
- **Resultado Líquido por Região** — SP lidera com maior captação líquida

## Preview
![Dashboard](dashboard_preview.png)

## Como rodar
```bash
pip install -r requirements.txt
python gerar_dados.py
```
Abrir `dashboard_financeiro.pbix` no Power BI Desktop.

## Stack
Python · Pandas · SQLite · Power BI · DAX