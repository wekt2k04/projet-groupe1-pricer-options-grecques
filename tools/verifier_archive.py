"""Contrôle de l'archive de remise (rôle Qualité & intégration).

L'archive doit contenir ce qu'exige le guide (annexe A : code, tests, notebooks, module Odoo, rapport avec Gantt)
et rien de ce qu'il faut exclure (environnements virtuels, caches, modèles Keras, archives imbriquées).
Usage : python tools/verifier_archive.py livrables/projet-groupe1-final.zip
"""
import sys
import zipfile

OBLIGATOIRES = ["README.md", "requirements.txt", "docker-compose.yml", "src/pricing.py", "src/data.py", "src/ml.py",
                "tests/test_pricing.py", "notebooks/01_donnees.ipynb", "notebooks/02_modele_python.ipynb",
                "notebooks/03_ia.ipynb", "odoo_addons/cours_derives/__manifest__.py", "models/lstm_vol.npz",
                "docs/rapport/rapport_final.pdf", "docs/gantt/gantt_realise.png", "docs/gantt/gantt_source.xlsx"]
INTERDITS = (".venv/", "__pycache__/", ".ipynb_checkpoints/", ".pytest_cache/", ".keras", ".h5", ".env", ".zip")


# ▼ SECTION S7-fatima (Qualité & intégration) : contrôle de l'archive de remise
# def verifier_archive(chemin_zip):
#     """Problèmes de l'archive de remise : fichiers exigés absents (annexe A du guide), fichiers à exclure présents."""
#     with zipfile.ZipFile(chemin_zip) as z:
#         noms = [n for n in z.namelist() if not n.endswith("/")]
#     prefixes = {n.split("/", 1)[0] for n in noms}
#     if len(prefixes) == 1 and all("/" in n for n in noms):          # archive avec un dossier racine
#         noms = [n.split("/", 1)[1] for n in noms]
#     problemes = [f"manquant : {f}" for f in OBLIGATOIRES if f not in noms]
#     problemes += [f"à exclure : {n}" for n in noms if any(i in n for i in INTERDITS)]
#     return problemes
# ▲ FIN SECTION S7-fatima


if __name__ == "__main__":
    problemes = verifier_archive(sys.argv[1])
    print("archive :", "conforme" if not problemes else f"{len(problemes)} problème(s)")
    for p in problemes:
        print("  -", p)
    sys.exit(1 if problemes else 0)
