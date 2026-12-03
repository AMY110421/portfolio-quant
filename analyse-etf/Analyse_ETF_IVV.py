"""Étude pédagogique : IVV et son indice, 2021 à 2025.
Source : https://www.ishares.com/us/products/239726/ishares-core-sp-500-etf
Table Calendar Year, lignes Total Return et Benchmark, en USD.
Les chiffres publiés sont arrondis au centième de point de pourcentage.
"""
from statistics import mean, stdev, correlation, linear_regression

annees = range(2021, 2026)
fonds = [28.66, -18.13, 26.27, 24.98, 17.85]
indice = [28.71, -18.11, 26.29, 25.02, 17.88]
ecarts = [f - i for f, i in zip(fonds, indice)]
for an, ecart in zip(annees, ecarts):
    print(an, "écart en points de base :", round(ecart * 100, 2))
# Données annuelles : aucun facteur racine de 252.
print("Écart moyen (pb) :", round(mean(ecarts) * 100, 2))
print("Tracking error annuelle estimée (pb) :", round(stdev(ecarts) * 100, 2))
print("Corrélation fonds/indice :", round(correlation(fonds, indice), 7))
# Régression exploratoire sur le rendement du marché, PAS sur la volatilité.
modele = linear_regression(indice, ecarts)
print("Pente et constante :", modele.slope, modele.intercept)
print("R² :", correlation(indice, ecarts) ** 2)
# Cinq observations arrondies : pas d'interprétation causale ni de
# comparaison directe avec une tracking error calculée sur données quotidiennes.
