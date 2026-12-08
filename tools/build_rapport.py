"""Assemble le rapport PDF à partir des sections docs/rapport/0*_*.md (pandoc + xelatex).

Les sections encore commentées (<!-- ... -->) n'apparaissent pas dans le PDF.
Le lien du dépôt GitHub figure sous le titre, avant le sommaire.
Usage : python tools/build_rapport.py [sortie.pdf] [mention d'état]
    python tools/build_rapport.py                                   → docs/rapport/rapport_final.pdf
    python tools/build_rapport.py docs/avancement/S5_rapport.pdf "État au 02/12/2026 (S5)"
"""
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DOSSIER = RACINE / "docs" / "rapport"
EQUIPE = "Groupe 1 : Assia, Fatima-ezzahraa, Hiba, Wilfried, Zineb"
DEPOT = "https://github.com/wekt2k04/projet-groupe1-pricer-options-grecques"
LIEN_DEPOT = "\\begin{center}\\small Dépôt du projet : \\url{" + DEPOT + "}\\end{center}\n"
ENTETE = r"""
\usepackage{float}
\floatplacement{figure}{H}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Projet 1 · Pricer d'options et Grecques}
\fancyhead[R]{\small Groupe 1}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
"""


def construire(sortie=DOSSIER / "rapport_final.pdf", etat="Rapport final"):
    sections = sorted(DOSSIER.glob("0[1-9]_*.md"))
    texte = "\n\n".join(s.read_text(encoding="utf-8") for s in sections)
    meta = (f"---\ntitle: \"Pricer d'options et Grecques\"\n"
            f"subtitle: \"Projet 1 · Module Finance des marchés et ERP · {etat}\"\n"
            f"author: \"{EQUIPE}\"\n"
            f"date: \"ENSA Safi, cycle ingénieur · Pr Abdelilah Jraifi · {date.today().strftime('%d/%m/%Y')}\"\n"
            f"lang: fr\n---\n\n")
    with tempfile.TemporaryDirectory() as tmp:
        source, entete, lien = Path(tmp) / "rapport.md", Path(tmp) / "entete.tex", Path(tmp) / "lien.tex"
        lien.write_text(LIEN_DEPOT, encoding="utf-8")
        source.write_text(meta + texte, encoding="utf-8")
        entete.write_text(ENTETE, encoding="utf-8")
        commande = ["pandoc", str(source), "-o", str(sortie), "--pdf-engine=xelatex", "--toc", "--toc-depth=2",
                    f"--resource-path={DOSSIER}", "-H", str(entete), "-B", str(lien),
                    "-V", "mainfont=Cambria", "-V", "monofont=Consolas", "-V", "fontsize=11pt",
                    "-V", "geometry:margin=2.2cm", "-V", "colorlinks=true", "-V", "linkcolor=black", "-V", "urlcolor=blue",
                    "-V", "toc-title=Sommaire", "-V", "documentclass=article"]
        resultat = subprocess.run(commande, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not Path(sortie).exists() or resultat.returncode != 0:
        raise RuntimeError("pandoc a échoué :\n" + resultat.stderr)
    return Path(sortie)


if __name__ == "__main__":
    sortie = Path(sys.argv[1]) if len(sys.argv) > 1 else DOSSIER / "rapport_final.pdf"
    etat = sys.argv[2] if len(sys.argv) > 2 else "Rapport final"
    print(construire(sortie, etat))
