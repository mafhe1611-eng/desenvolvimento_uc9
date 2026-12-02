import pandas as pd
import numpy as np

np.random.seed(42)
n = 90
datas = pd.date_range("2025-01-01", periods=n, freq="D")
vendas = (np.linspace(100, 160, n) + 20 * np.sin(np.arange(n) * 2 * np.pi / 7)
          + np.random.normal(0, 12, n)).clip(40).round(0).astype(int)
lojas = np.random.choice(["Centro", "Norte", "Sul"], size=n)

df_vendas = pd.DataFrame({
    "data": datas,
    "loja": lojas,
    "vendas": vendas,
    "dia_semana": datas.day_name()
})

# Dimensão de lojas (tem uma loja a mais: Oeste)
df_lojas = pd.DataFrame({
    "loja": ["Centro", "Norte", "Sul", "Oeste"],
    "regiao": ["Capital", "Zona N", "Zona S", "Zona O"],
    "metros_quad": [120, 90, 100, 80],
    "gerente": ["Ana", "Bruno", "Carla", "Diego"]
})

print("Vendas:", df_vendas.shape)
print("Lojas:", df_lojas.shape)
print(df_vendas.head())
print(df_lojas)

inner = pd.merge(df_vendas, df_lojas, on="loja", how="inner") #inner join = mantem as lojas das duas tabelas
left  = pd.merge(df_vendas, df_lojas, on="loja", how="left") #left join = mantem todas as linhas da tabela da esquerda
outer = pd.merge(df_vendas, df_lojas, on="loja", how="outer") #outer join = mantem tudo das duas tabelas
print("Inner:", len(inner), "Left:", len(left), "Outer:", len(outer))

dv = df_vendas.duplicated().sum()
dl = df_lojas.duplicated().sum()

print("Duplicatas em Vendas:", dv)
print("Duplicatas em Lojas:", dl)

nova_linha = pd.DataFrame({ #nova linha
    "loja": ["Centro"],
    "regiao": ["Capital"],
    "metros_quad": [120],
    "gerente": ["Marcos"]  
})
df_lojas_dup = pd.concat([df_lojas, nova_linha], ignore_index=True)
print(df_lojas_dup)

merge_dup = pd.merge(df_vendas, df_lojas_dup, on="loja", how="inner")
print("Vendas originais:", len(df_vendas))
print("Vendas com loja duplicada:", len(merge_dup))

cd = df_vendas["loja"].value_counts()
print("Contagem de vendas por loja:", cd)

media_geral = df_vendas["vendas"].mean() #1
amostra_a = df_vendas.sample(frac=0.2, random_state=1) #2
media_a = amostra_a["vendas"].mean()
amostra_b = df_vendas[df_vendas["loja"] == "Centro"] #3
media_b = amostra_b["vendas"].mean()
amostra_c = df_vendas[df_vendas["data"].dt.dayofweek >= 5] #4
media_c = amostra_c["vendas"].mean()

print("Média geral:", media_geral)
print("Amostra A:", media_a)
print("Amostra B:", media_b)
print("Amostra C:", media_c)
