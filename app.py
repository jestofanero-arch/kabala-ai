import random
import numpy as np
import streamlit as st
from collections import Counter
import matplotlib.pyplot as plt

st.title("🎰 KÁBALA AI SIMPLE")

# Datos de ejemplo (puedes cambiar después)
sorteos = [
    [8, 19, 20, 25, 35, 36],
    [3, 7, 16, 29, 34, 40],
    [1, 5, 12, 18, 22, 30],
    [4, 9, 15, 21, 28, 33],
    [6, 11, 14, 23, 31, 39],
]

# FRECUENCIA
todos = [n for s in sorteos for n in s]
freq = Counter(todos)

numeros = list(range(1, 41))
frecuencia = [freq[n] for n in numeros]

# GRÁFICO
st.subheader("📊 Frecuencia")
fig, ax = plt.subplots()
ax.bar(numeros, frecuencia)
st.pyplot(fig)

# MONTE CARLO
def monte_carlo(iteraciones=50000):
    conteo = Counter()
    for _ in range(iteraciones):
        comb = random.sample(numeros, 6)
        for n in comb:
            conteo[n] += 1
    total = sum(conteo.values())
    return {n: conteo[n]/total for n in numeros}

st.subheader("🎲 Monte Carlo")
prob = monte_carlo()

top = sorted(prob.items(), key=lambda x: x[1], reverse=True)[:10]
st.write(top)

# GENERADOR
def generar():
    pesos = np.array([prob[n] for n in numeros])
    pesos = pesos / pesos.sum()

    while True:
        comb = list(np.random.choice(numeros, 6, replace=False, p=pesos))
        comb.sort()
        pares = sum(1 for x in comb if x % 2 == 0)
        if 2 <= pares <= 4:
            return comb

st.subheader("🎯 Combinaciones")

for i in range(5):
    st.write(generar())
