"""Annexe A du rapport : valeurs de référence de bs_price et greeks, pour les groupes 4, 5, 6, 7 et 9.

Un groupe qui réutilise notre pricer (ou le réécrit) compare ses sorties à ce tableau : mêmes unités que
docs/cadrage/CONVENTIONS.md (T en années, r continu, σ annualisée ; Theta par an, Vega pour 1,00 de σ, Rho pour 1,00 de r).
Usage : python tools/valeurs_reference.py   (écrit docs/rapport/08_annexe_valeurs_reference.md)
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "src"))
from pricing import bs_price, greeks  # noqa: E402

SORTIE = RACINE / "docs/rapport/08_annexe_valeurs_reference.md"
CAS = [(100, 100, 1.0, 0.05, 0.20), (100, 110, 0.5, 0.03, 0.25), (120, 100, 2.0, 0.0, 0.30), (90, 100, 0.25, 0.04, 0.35)]


def _fr(x, d=4):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


# ▼ SECTION S7-wilfried (Quant / data) : table des valeurs de référence
def table_reference(cas=CAS):
    """Présente le prix et les cinq Grecques du call et du put pour chaque cas."""
    lignes = [
        "| S | K | T | r | σ | Type | Prix | Delta | Gamma | Vega | Theta | Rho |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for spot, strike, maturite, taux, sigma in cas:
        parametres = (spot, strike, maturite, taux, sigma)
        for kind in ("call", "put"):
            prix = float(bs_price(*parametres, kind))
            g = greeks(*parametres, kind)
            lignes.append(
                f"| {spot} | {strike} | {_fr(maturite, 2)} | {_fr(taux, 2)} | {_fr(sigma, 2)} "
                f"| {kind} | {_fr(prix)} | {_fr(g['delta'])} | {_fr(g['gamma'])} "
                f"| {_fr(g['vega'], 3)} | {_fr(g['theta'], 3)} | {_fr(g['rho'], 3)} |"
            )
    return "\n".join(lignes)
# ▲ FIN SECTION S7-wilfried


def ecrire(chemin=SORTIE):
    texte = ("# Annexe A. Valeurs de référence pour les groupes qui réutilisent le pricer\n\n"
             "Les groupes 4, 5, 6, 7 et 9 appellent `bs_price` et `greeks`. Pour vérifier une intégration, comparer ses "
             "sorties à ce tableau, produit par `tools/valeurs_reference.py` à partir de `src/pricing.py`. Unités : "
             "`T` en années, `r` taux continu, `σ` annualisée ; Theta par an, Vega pour 1,00 de σ, Rho pour 1,00 de r "
             "(`docs/cadrage/CONVENTIONS.md`). La première ligne est le cas de référence du cours. Un contrôle automatique "
             "est disponible : `python tools/qualite.py`.\n\n" + table_reference() + "\n")
    Path(chemin).write_text(texte, encoding="utf-8")
    return texte


if __name__ == "__main__":
    ecrire()
    print(SORTIE.relative_to(RACINE))
