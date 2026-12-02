import matplotlib.pyplot as plt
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

media_geral = df_vendas["vendas"].mean() #1
amostra_a = df_vendas.sample(frac=0.2, random_state=1) #2
media_a = amostra_a["vendas"].mean()
amostra_b = df_vendas[df_vendas["loja"] == "Centro"] #3
media_b = amostra_b["vendas"].mean()
amostra_c = df_vendas[df_vendas["data"].dt.dayofweek >= 5] #4
media_c = amostra_c["vendas"].mean()

grupos = ["População", "Amostra A", "Amostra B", "Amostra C"]
medias = [media_geral, media_a, media_b, media_c]

plt.figure(figsize=(8, 5))
plt.bar(grupos, medias)
plt.title("Comparação das médias")
plt.ylabel("Média de vendas")

for i, valor in enumerate(medias):
    plt.text(i, valor + 0.5, f"{valor:.2f}", ha="center")

plt.show()