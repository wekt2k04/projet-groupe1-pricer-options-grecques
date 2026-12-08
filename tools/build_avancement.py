"""Point d'avancement d'une séance en PDF : docs/avancement/S<n>_point_avancement.md → .pdf (pandoc + xelatex).

Le lien du dépôt GitHub est ajouté automatiquement, sous le paragraphe d'en-tête, dans chaque point d'avancement.
Usage : python tools/build_avancement.py S5
"""
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DEPOT = "https://github.com/wekt2k04/projet-groupe1-pricer-options-grecques"


def avec_lien_depot(texte):
    """Insère « Dépôt du projet : <lien> » après le paragraphe qui suit le titre (sans doublon)."""
    if DEPOT in texte:
        return texte
    blocs = texte.replace("\r\n", "\n").split("\n\n")
    position = 1
    while position < len(blocs) and blocs[position].lstrip().startswith("#"):
        position += 1
    blocs.insert(min(position + 1, len(blocs)), f"**Dépôt du projet :** <{DEPOT}>")
    return "\n\n".join(blocs)


def construire(semaine):
    source = RACINE / "docs" / "avancement" / f"{semaine}_point_avancement.md"
    sortie = source.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        temporaire = Path(tmp) / source.name
        temporaire.write_text(avec_lien_depot(source.read_text(encoding="utf-8")), encoding="utf-8")
        commande = ["pandoc", str(temporaire), "-o", str(sortie), "--pdf-engine=xelatex",
                    f"--resource-path={source.parent}",
                    "-V", "mainfont=Cambria", "-V", "monofont=Consolas", "-V", "fontsize=11pt",
                    "-V", "geometry:margin=2cm", "-V", "lang=fr", "-V", "pagestyle=plain",
                    "-V", "colorlinks=true", "-V", "urlcolor=blue", "-V", "linkcolor=black"]
        resultat = subprocess.run(commande, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if resultat.returncode != 0 or not sortie.exists():
        raise RuntimeError("pandoc a échoué :\n" + resultat.stderr)
    return sortie


if __name__ == "__main__":
    print(construire(sys.argv[1] if len(sys.argv) > 1 else "S5"))
