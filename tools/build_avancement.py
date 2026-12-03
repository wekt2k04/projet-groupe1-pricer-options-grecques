"""Point d'avancement d'une séance en PDF : docs/avancement/S<n>_point_avancement.md → .pdf (pandoc + xelatex).

Usage : python tools/build_avancement.py S5
"""
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def construire(semaine):
    source = RACINE / "docs" / "avancement" / f"{semaine}_point_avancement.md"
    sortie = source.with_suffix(".pdf")
    commande = ["pandoc", str(source), "-o", str(sortie), "--pdf-engine=xelatex", f"--resource-path={source.parent}",
                "-V", "mainfont=Cambria", "-V", "monofont=Consolas", "-V", "fontsize=11pt", "-V", "geometry:margin=2cm",
                "-V", "lang=fr", "-V", "pagestyle=plain"]
    resultat = subprocess.run(commande, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if resultat.returncode != 0 or not sortie.exists():
        raise RuntimeError("pandoc a échoué :\n" + resultat.stderr)
    return sortie


if __name__ == "__main__":
    print(construire(sys.argv[1] if len(sys.argv) > 1 else "S5"))
