"""Contrôle qualité d'un pricer (rôle Qualité & intégration).

- verifier_pricer : un pricer (bs_price, greeks) redonne-t-il les valeurs du cours, la parité call-put et des
  Grecques cohérentes avec ses propres prix ? Utilisable par les groupes 4, 5, 6, 7 et 9 qui reprennent le nôtre.
La fonction renvoie la liste des problèmes trouvés ; une liste vide signifie « conforme ».
Usage : python tools/qualite.py
"""
import math
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]

# Cas de référence du cours (S = K = 100, T = 1, r = 5 %, σ = 20 %) : docs/cadrage/CONVENTIONS.md
REFERENCE = {"call": {"prix": 10.4506, "delta": 0.6368, "gamma": 0.0188, "vega": 37.524, "theta": -6.414, "rho": 53.2325},
             "put": {"prix": 5.5735, "delta": -0.3632, "gamma": 0.0188, "vega": 37.524, "theta": -1.6579, "rho": -41.8905}}


# ▼ SECTION S5-fatima (Qualité & intégration) : contrôle d'un pricer
# def verifier_pricer(bs_price, greeks, tolerance=1e-3):
#     """Écarts d'un pricer aux valeurs du cours, à la parité call-put et à ses propres dérivées numériques."""
#     ecarts = []
#     for kind, attendu in REFERENCE.items():
#         obtenu = {"prix": float(bs_price(100, 100, 1, 0.05, 0.20, kind))}
#         obtenu.update({k: float(v) for k, v in greeks(100, 100, 1, 0.05, 0.20, kind).items()})
#         for cle, valeur in attendu.items():
#             if abs(obtenu[cle] - valeur) > tolerance * max(1.0, abs(valeur)):
#                 ecarts.append(f"{kind} {cle} : obtenu {obtenu[cle]:.6g}, attendu {valeur}")
#     grille = [(S, 100.0, T, 0.03, 0.25) for S in (80.0, 100.0, 120.0) for T in (0.25, 2.0)]
#     for S, K, T, r, s in grille:
#         C, P = float(bs_price(S, K, T, r, s, "call")), float(bs_price(S, K, T, r, s, "put"))
#         if abs(C - P - (S - K * math.exp(-r * T))) > 1e-8:
#             ecarts.append(f"parité call-put violée (S={S}, T={T})")
#         for kind in ("call", "put"):
#             g = {k: float(v) for k, v in greeks(S, K, T, r, s, kind).items()}
#             V = lambda S_=S, T_=T, r_=r, s_=s: float(bs_price(S_, K, T_, r_, s_, kind))
#             h = 1e-4
#             numerique = {"delta": (V(S_=S + h) - V(S_=S - h)) / (2 * h),
#                          "vega": (V(s_=s + h) - V(s_=s - h)) / (2 * h),
#                          "theta": -(V(T_=T + h) - V(T_=T - h)) / (2 * h),
#                          "rho": (V(r_=r + h) - V(r_=r - h)) / (2 * h)}
#             for cle, valeur in numerique.items():
#                 if abs(g[cle] - valeur) > 1e-4 * max(1.0, abs(valeur)):
#                     ecarts.append(f"{kind} {cle} incohérent avec le prix (S={S}, T={T}) : {g[cle]:.6g} contre {valeur:.6g}")
#     return ecarts
# ▲ FIN SECTION S5-fatima


if __name__ == "__main__":
    sys.path.insert(0, str(RACINE / "src"))
    from pricing import bs_price, greeks
    problemes = verifier_pricer(bs_price, greeks)
    print("pricer :", "conforme" if not problemes else f"{len(problemes)} problème(s)")
    for p in problemes:
        print("  -", p)
    sys.exit(1 if problemes else 0)
