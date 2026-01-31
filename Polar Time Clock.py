import datetime as dt
import numpy as np
import matplotlib.pyplot as plt

# Obtém o horário atual
now = dt.datetime.now()
h, m, s = now.hour % 12, now.minute, now.second

# Configuração do gráfico
fig = plt.figure(figsize=(5, 5))
ax = plt.subplot(111, polar=True)

# Criação das barras horizontais em coordenadas polares
# h/12, m/60 e s/60 convertem o tempo em uma fração do círculo (2 * pi)
ax.barh(3, 2 * np.pi * (h / 12), color="purple")
ax.barh(2, 2 * np.pi * (m / 60), color="orange")
ax.barh(1, 2 * np.pi * (s / 60), color="cyan")

# Remove os eixos e marcas para uma estética limpa
ax.set_yticks([])
ax.set_xticks([])

# Define o título com o horário formatado
ax.set_title(now.strftime("%H:%M:%S"), fontsize=16)

plt.show()