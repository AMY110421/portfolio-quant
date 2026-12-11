"""Étude pédagogique : obligation fictive de nominal 100, coupon annuel fixe.
Exécuter : python obligation.py (Python 3, aucune dépendance).
Évaluation juste après coupon : pas de coupon couru. Flux contractuels supposés
payés intégralement, sans option. Pas de cotations Bloomberg ou de marché.
"""
from math import isclose

def prix(flux, taux):
    return sum(cf / (1 + taux)**t for t, cf in enumerate(flux, 1))

def rendement(flux, prix_observe):
    """Dichotomie pour des flux positifs et un prix dans l'intervalle testé."""
    bas, haut = -0.5, 1.0
    if not prix(flux, haut) <= prix_observe <= prix(flux, bas):
        raise ValueError("Prix hors intervalle de recherche")
    for _ in range(90):
        milieu = (bas + haut) / 2
        if prix(flux, milieu) > prix_observe:
            bas = milieu
        else:
            haut = milieu
    return (bas + haut) / 2

def etude():
    flux = [4, 4, 4, 4, 104]
    y = 0.05
    p = prix(flux, y)
    # Contrôle indépendant du prix : annuité géométrique + nominal actualisé.
    assert isclose(p, 4 * (1-(1+y)**-5)/y + 100/(1+y)**5)
    assert isclose(rendement(flux, p), y)
    assert isclose(prix(flux, 0.04), 100)
    d = sum(t*cf/(1+y)**(t+1) for t, cf in enumerate(flux, 1))/p
    c = sum(t*(t+1)*cf/(1+y)**(t+2) for t, cf in enumerate(flux, 1))/p
    h = 0.0001
    assert isclose(d, (prix(flux,y-h)-prix(flux,y+h))/(2*h*p), rel_tol=1e-6)
    assert isclose(c, (prix(flux,y+h)+prix(flux,y-h)-2*p)/(h*h*p), rel_tol=1e-6)
    print(f"Prix : {p:.4f} | YTM recalculé : {rendement(flux,p):.2%}")
    print(f"Duration modifiée : {d:.4f} | Convexité : {c:.4f}")
    for choc in [-0.01, 0.01]:
        exact = prix(flux, y+choc)/p - 1
        approx = -d*choc + c*choc**2/2
        print(f"Choc {choc*10000:+.0f} pb : variation {exact:.3%}, approximation {approx:.3%}")
    # Benchmark fictif en même devise et de même échéance, maintenu fixe.
    print(f"Spread simple sur référence à 3 % : {(y-0.03)*10000:.0f} pb")
if __name__ == "__main__":
    etude()
