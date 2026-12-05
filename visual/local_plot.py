import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import json

# 1. Mentett adatok visszatöltése
data = np.load("last10_shannon_results.npz")
entropies = data["entropies"]
indices = data["indices"]
avgs = data["avgs"]
fails = data["fails"]

with open("data/hungarian-word-letter-list.json", "r", encoding="utf-8") as f:
    guesses = json.load(f)

# 2. Korreláció az 1. körös entrópia és a tényleges átlagos lépésszám között
corr = np.corrcoef(entropies, avgs)[0, 1]
print(f"Pearson-korreláció (entrópia vs. átlagos tipp): {corr:.3f}")
print(f"Legjobb átlag: {avgs.min():.3f} | Legrosszabb a top 100-ból: {avgs.max():.3f}")
print(f"Különbség a legjobb és a 100. között: {avgs.max() - avgs.min():.3f} lépés")

# 3. Top 10 kiírása tényleges átlagos lépésszám szerint rendezve
order = np.argsort(avgs)
print("\nlast 10 kezdőszó tényleges átlagos lépésszám szerint:")
for rank, i in enumerate(order[:10], start=1):
    print(f"{rank:2d}. index={indices[i]:4d} | átlag={avgs[i]:.3f} | 1. kör entrópia={entropies[i]:.3f} bit szó =", guesses[indices[i]] )

plt.figure(figsize=(8, 5))
plt.scatter(entropies, avgs, color="steelblue", edgecolors="black", alpha=0.85)
# plt.colorbar(sc, label="Bukások száma (>6 tipp)")
plt.xlabel("1. körös Shannon-entrópia (bit)")
plt.ylabel("Tényleges átlagos lépésszám (ENOG)")
plt.title(f"Top 100 kezdőszó: 1. körös entrópia vs. valós teljesítmény (r = {corr:.2f})")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()