"""Prévision LSTM du jour, pour la démonstration de soutenance : volatilité des 5 prochains jours de bourse et prix
d'un call à la monnaie à 30 jours avec la volatilité historique et avec la volatilité prédite, côte à côte.

Le calcul est celui du bouton Odoo « Prédire la volatilité » (src/ml.py, inférence NumPy), hors d'Odoo.
Usage : python tools/prevision_du_jour.py [data/aapl_10y_fallback.csv] [models/lstm_vol.npz]
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "src"))
from ml import load_model, predict_vol  # noqa: E402
from pricing import bs_price  # noqa: E402


# ▼ SECTION S7-assia (Ingénieure IA) : prévision du jour à partir des derniers cours
# def prevoir(chemin_prix, chemin_modele):
#     """Dernier cours, volatilité historique sur un an et volatilité prévue par le LSTM (annualisées, en décimal)."""
#     prix = pd.read_csv(chemin_prix, parse_dates=["Date"], index_col="Date")["Close"].dropna()
#     rendements = np.log(prix / prix.shift(1)).dropna().to_numpy()
#     meta = load_model(chemin_modele)[1]
#     return {"date": str(prix.index[-1].date()), "spot": float(prix.iloc[-1]), "horizon": meta["horizon"],
#             "sigma_hist_1an": float(rendements[-252:].std(ddof=1) * np.sqrt(252)),
#             "sigma_lstm": predict_vol(rendements, chemin_modele)}
# ▲ FIN SECTION S7-assia


if __name__ == "__main__":
    args = sys.argv[1:] + [str(RACINE / "data/aapl_10y_fallback.csv"), str(RACINE / "models/lstm_vol.npz")][len(sys.argv[1:]):]
    p = prevoir(*args[:2])
    r = json.loads((RACINE / "docs/figures/parametres_aapl.json").read_text(encoding="utf-8"))["r"]
    K, T = round(p["spot"]), 30 / 365
    print(f"Dernière clôture : {p['date']}, S0 = {p['spot']:.2f} ; r = {r:.4%}")
    print(f"σ historique (1 an) = {p['sigma_hist_1an']:.2%} → call K = {K}, 30 jours : {float(bs_price(p['spot'], K, T, r, p['sigma_hist_1an'])):.4f}")
    print(f"σ prédite par le LSTM ({p['horizon']} jours) = {p['sigma_lstm']:.2%} → même call : {float(bs_price(p['spot'], K, T, r, p['sigma_lstm'])):.4f}")
