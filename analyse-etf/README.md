# IVV suit-il fidèlement le S&P 500 ?

Comparaison des rendements annuels en dollars de l’ETF IVV et de son indice, de 2021 à 2025. Les données figurent dans le script et proviennent du [tableau de performance iShares](https://www.ishares.com/us/products/239726/ishares-core-sp-500-etf) : lignes « Total Return » et « Benchmark ».

Depuis la racine du dépôt, avec Python 3.10 ou plus récent, sans paquet supplémentaire :

```bash
python analyse-etf/Analyse_ETF_IVV.py
```

| Indicateur | Résultat |
| --- | ---: |
| Écart annuel moyen (ETF moins indice) | −3,2 points de base |
| Tracking error annuelle estimée | 1,3 point de base (0,013 %) |
| Corrélation des rendements annuels | 0,9999998 |

L’ETF a légèrement sous-performé son indice chacune des cinq années. L’écart moyen mesure ce retard ; la tracking error mesure sa variabilité (écart-type d’échantillon). Les rendements étant déjà annuels, aucun facteur d’annualisation supplémentaire n’est appliqué.

Le script explore aussi la relation entre le rendement annuel de l’indice et l’écart de suivi par régression linéaire. Cinq observations, arrondies au centième de point de pourcentage, ne permettent pas d’attribuer cet écart à une cause ni d’étudier les variations quotidiennes.
