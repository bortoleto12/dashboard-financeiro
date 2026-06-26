import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sqlite3
import os

np.random.seed(42)
n = 1000

datas = [datetime(2024,1,1) + timedelta(days=np.random.randint(0,365)) for _ in range(n)]

df = pd.DataFrame({
    'data': datas,
    'produto': np.random.choice(['Fundo A','Fundo B','Ação C','ETF D'], n),
    'regiao': np.random.choice(['SP','RJ','MG','RS'], n),
    'captacao': np.random.lognormal(8, 1, n).round(2),
    'resgate': np.random.lognormal(7.5, 1, n).round(2),
    'clientes_ativos': np.random.randint(50, 500, n)
})
df['resultado_liquido'] = df['captacao'] - df['resgate']

os.makedirs('data', exist_ok=True)

conn = sqlite3.connect('data/financeiro.db')
df.to_sql('movimentacoes', conn, if_exists='replace', index=False)
conn.close()

df.to_excel('data/dados_financeiros.xlsx', index=False)
print(f"✓ {n} registros gerados!")
print(df.head())