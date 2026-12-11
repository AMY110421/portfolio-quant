# Apple 2,40 % 2023 : du rendement au prix
Obligation d’entreprise USD, ISIN US037833AK68, échéance 3 mai 2023. Coupon semestriel, base 30/360, nominal 100. [Conditions d’émission déposées à la SEC](https://www.sec.gov/Archives/edgar/data/320193/000119312513189053/d529903dfwp.htm).

| Règlement | Rendement | Prix clean | Couru | Prix dirty | Duration modifiée |
|---|---:|---:|---:|---:|---:|
| 03/05/2013, émission | 2,415 % | 99,86744 | 0 | 99,86744 | 8,8421 |
| 03/08/2017, scénario fictif | 3,000 % | 96,85051 | 0,60000 | 97,45051 | 5,2866 |

L’émission est publiée à 99,867. L’écart de 0,00044 point est compatible avec les arrondis du document. La deuxième ligne illustre le coupon couru : 90 jours conventionnels sur 180, soit la moitié du coupon de 1,20. Le rendement de 3 % est une hypothèse, pas une cotation historique.

Exécution : installer xlsxwriter puis lancer `python apple_2023.py` pour produire Apple_Flow_Credit.xlsx. Python actualise les flux et retrouve le rendement par dichotomie. Excel utilise PRICE, YIELD, MDURATION et DAYS360. Exemple pédagogique sur deux dates régulières, sans données Bloomberg ni intégration YAS.
