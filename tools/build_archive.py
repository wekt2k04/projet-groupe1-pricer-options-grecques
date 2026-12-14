"""Archive de remise (code source zippé, exigé en S7) : docs/remise/projet-groupe1-final.zip.

Contient les fichiers suivis par Git (et les nouveaux fichiers non ignorés), sous un dossier racine
projet-groupe1/, sauf le dossier docs/remise lui-même. Vérification : python tools/verifier_archive.py <archive>.
Usage : python tools/build_archive.py
"""
import subprocess
import zipfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "docs" / "remise" / "projet-groupe1-final.zip"


def construire(sortie=SORTIE):
    fichiers = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=RACINE,
                              capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines()
    fichiers = sorted(f for f in set(fichiers) if not f.startswith("docs/remise/") and (RACINE / f).is_file())
    sortie.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(sortie, "w", zipfile.ZIP_DEFLATED) as z:
        for f in fichiers:
            info = zipfile.ZipInfo(f"projet-groupe1/{f}", date_time=(2026, 12, 16, 12, 0, 0))   # archive reproductible
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (RACINE / f).read_bytes())
    return sortie, len(fichiers)


if __name__ == "__main__":
    chemin, n = construire()
    print(f"{chemin.relative_to(RACINE)} : {n} fichiers")
