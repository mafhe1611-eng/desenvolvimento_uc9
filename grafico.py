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


plt.figure(figsize=(10, 5))
plt.plot(df_vendas["data"], df_vendas["vendas"])
plt.title("Vendas ao longo do tempo")
plt.xlabel("Data")
plt.ylabel("Vendas")
plt.grid(True)

plt.show()

