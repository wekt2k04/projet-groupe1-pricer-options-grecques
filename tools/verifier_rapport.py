"""Relecture croisée des chiffres du rapport (rôle Qualité & intégration).

Chaque chiffre des tableaux de résultats du rapport (sections 3.4 et 5.3) doit être celui des sorties exécutées des
notebooks (docs/figures/*.csv), arrondi à 4 décimales. Renvoie la liste des écarts ; liste vide = rapport conforme.
Usage : python tools/verifier_rapport.py
"""
import csv
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def _fr(x, decimales=4):
    """Nombre au format du rapport : 4 décimales, virgule décimale, signe moins typographique (−0,4735)."""
    return f"{x:.{decimales}f}".replace(".", ",").replace("-", "−")


# ▼ SECTION S6-fatima (Qualité & intégration) : relecture croisée des chiffres du rapport
def verifier_chiffres_rapport(
    dossier_rapport=RACINE / "docs/rapport",
    dossier_figures=RACINE / "docs/figures"
):
    """
    Qualité & intégration : relecture croisée des chiffres du rapport.

    Compare les résultats des fichiers CSV générés par les notebooks
    avec les valeurs présentées dans les tableaux Markdown des sections
    3.4 et 5.3 du rapport.
    Retourne la liste des écarts détectés.
    """
    ecarts = []

    # Vérification des résultats IA (RMSE et QLIKE)
    texte_ia = (Path(dossier_rapport) / "05_ia.md").read_text(
        encoding="utf-8"
    )

    with open(Path(dossier_figures) / "resultats_ia.csv", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            for metrique in ("RMSE", "QLIKE"):
                attendu = _fr(float(ligne[metrique]))
                motif = (
                    rf"\|\s*{re.escape(ligne['variante'])}\s*"
                    rf"\|\s*{re.escape(ligne['modèle'])}\s*\|(.*)\|"
                )
                trouve = re.search(motif, texte_ia)

                if not trouve or attendu not in trouve.group(1):
                    ecarts.append(
                        f"05_ia.md : {ligne['variante']} "
                        f"{ligne['modèle']} {metrique} devrait valoir {attendu}"
                    )

    # Vérification des résultats AAPL (prix et delta)
    texte_py = (Path(dossier_rapport) / "03_donnees_python.md").read_text(
        encoding="utf-8"
    )

    with open(Path(dossier_figures) / "resultats_aapl.csv", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            trouve = re.search(
                rf"\|\s*{re.escape(ligne['option'].capitalize())}\s*\|(.*)\|",
                texte_py
            )

            for cle in ("prix", "delta"):
                attendu = _fr(float(ligne[cle]))

                if not trouve or attendu not in trouve.group(1):
                    ecarts.append(
                        f"03_donnees_python.md : {ligne['option']} "
                        f"{cle} devrait valoir {attendu}"
                    )

    return ecarts
# ▲ FIN SECTION S6-fatima


if __name__ == "__main__":
    ecarts = verifier_chiffres_rapport()
    print("rapport :", "conforme" if not ecarts else f"{len(ecarts)} écart(s)")
    for e in ecarts:
        print("  -", e)
    sys.exit(1 if ecarts else 0)
