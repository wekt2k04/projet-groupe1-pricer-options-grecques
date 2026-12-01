"""Schéma de base de données tel qu'implémenté (docs/figures/schema_bdd_final.png), matplotlib seul.

La version prévisionnelle de la S1 est conservée dans docs/cadrage/schema_bdd_S1.jpg.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = "DejaVu Sans"
OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "figures" / "schema_bdd_final.png"
LH = 0.34  # hauteur d'une ligne de texte

# nom -> (x, y_haut, largeur, couleur du titre, titre, [(sous-titre, fond, [lignes])])
BOXES = {
    "option": (0.2, 9.6, 7.2, "#0B3C5D", "cours.option   (TP 0, étendu par _inherit)", [
        ("Existant (TP 0) : conservé, noms gardés", "#EEEEEE", [
            "name · type (call/put) · position (long/short) · quantity · portfolio_id",
            "S0 · S_T · K · premium · r · T · sigma",
            "calculés : payoff · profit · break_even · moneyness · bs_price"]),
        ("Ajouté : Grecques, calculées et stockées (src/pricing.py)", "#E3F4EA", [
            "greeks_delta · greeks_gamma · greeks_vega · greeks_theta · greeks_rho",
            "@api.depends('type', 'S0', 'K', 'T', 'r', 'sigma', 'sigma_lstm')",
            "point_ids → cours.option.point (courbe Delta(S))"]),
        ("Ajouté : IA (src/ml.py, inférence NumPy)", "#F7E6F0", [
            "volatility_id → cours.volatility · prediction_id → cours.vol.prediction",
            "sigma_lstm · bs_price_lstm (prix avec σ prédite)",
            "boutons : Calculer · Courbe Delta(S) · Prédire la volatilité"])]),
    "portfolio": (0.2, 3.0, 7.2, "#0B3C5D", "cours.portfolio   (TP 0, étendu)", [
        ("Existant : option_ids, forward_ids, totaux · Ajouté :", "#FFF3D6", [
            "delta_total = Σ signe(position) × quantité × greeks_delta"])]),
    "point": (8.9, 9.6, 5.9, "#00795A", "cours.option.point   (nouveau)", [
        ("", "#FFFFFF", ["option_id · moneyness_pct (50 % à 150 % du strike)",
                         "spot · delta · gamma : 21 points, vue graphique"])]),
    "pred": (8.9, 7.4, 5.9, "#A64D79", "cours.vol.prediction   (nouveau)", [
        ("", "#FFFFFF", ["name · volatility_id · date_prevision · horizon_jours",
                         "vol_historique · vol_predite · modele (LSTM V1)"])]),
    "vol": (8.9, 5.1, 5.9, "#5B6B7A", "cours.volatility   (TP 0, réutilisé)", [
        ("", "#FFFFFF", ["name · prices (série de clôtures, texte)",
                         "vol_hist · vol_ewma · vol_annual : entrée du LSTM"])]),
    "hors": (8.9, 2.6, 5.9, "#8A8A8A", "Non étendus (TP 0)", [
        ("", "#F4F4F4", ["cours.forward · cours.markowitz · cours.capm"])]),
}

fig, ax = plt.subplots(figsize=(15, 10.2), dpi=130)
ax.set_xlim(0, 15); ax.set_ylim(0, 10.6); ax.axis("off")
ax.text(0.2, 10.25, "Schéma de base de données — Groupe 1 · Pricer d'Options & Grecques (tel qu'implémenté)",
        fontsize=14, fontweight="bold", color="#0B3C5D")
anchor = {}
for key, (x, y, w, col, title, sections) in BOXES.items():
    top = y
    ax.add_patch(Rectangle((x, y - 0.42), w, 0.42, color=col))
    ax.text(x + 0.12, y - 0.21, title, va="center", fontsize=10.5, fontweight="bold", color="white")
    y -= 0.42
    for sub, bg, lines in sections:
        h = LH * (len(lines) + (1 if sub else 0)) + 0.12
        ax.add_patch(Rectangle((x, y - h), w, h, facecolor=bg, edgecolor="#9AA5AE", lw=0.8))
        yy = y - 0.08
        if sub:
            ax.text(x + 0.12, yy - LH / 2, sub, va="center", fontsize=9, fontweight="bold", color="#222222")
            yy -= LH
        for ln in lines:
            ax.text(x + 0.12, yy - LH / 2, ln, va="center", fontsize=9, color="#222222")
            yy -= LH
        y -= h
    ax.add_patch(Rectangle((x, y), w, top - y, fill=False, edgecolor="#333333", lw=1.2))
    anchor[key] = (x, y, w, top)


def arrow(a, b, label, side_a, side_b, dashed=False, frac=0.5, ya=None):
    def pt(k, side):
        x, y0, w, y1 = anchor[k]
        return {"r": (x + w, (y0 + y1) / 2), "l": (x, (y0 + y1) / 2), "t": (x + w / 2, y1), "b": (x + w / 2, y0)}[side]
    p, q = pt(a, side_a), pt(b, side_b)
    if ya is not None:
        p = (p[0], ya)
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#444444", lw=1.2,
                                                    ls="--" if dashed else "-", shrinkA=2, shrinkB=2))
    ax.text(p[0] + frac * (q[0] - p[0]), p[1] + frac * (q[1] - p[1]) + 0.12, label, ha="center", fontsize=8.5, color="#444444",
            bbox=dict(fc="white", ec="none", pad=1))


arrow("portfolio", "option", "One2many option_ids (TP 0)", "t", "b")
arrow("option", "point", "One2many\npoint_ids", "r", "l", frac=0.5, ya=8.95)
arrow("option", "pred", "Many2one\nprediction_id", "r", "l", frac=0.5, ya=6.85)
arrow("option", "vol", "Many2one\nvolatility_id", "r", "l", frac=0.5, ya=4.6)
arrow("pred", "vol", "Many2one", "b", "t", frac=0.5)
ax.text(0.2, 0.25, "Noms de champs : ceux du module réel du TP 0 (pas de spot / strike / maturite / taux / volatilite, "
        "qui feraient doublon). Unités : docs/cadrage/CONVENTIONS.md.", fontsize=9, color="#555555")
fig.savefig(OUT, bbox_inches="tight")
print("ok", OUT)
