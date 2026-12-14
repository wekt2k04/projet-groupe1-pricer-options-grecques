"""Section S7-fatima : le contrôle de l'archive trouve les manques et les fichiers à exclure."""
import zipfile

from sections import RACINE, exiger_section


def test_verifier_archive(tmp_path):
    exiger_section("tools/verifier_archive.py", "S7-fatima", "docs/taches/fatima-ezzahraa_s7.md")
    from verifier_archive import OBLIGATOIRES, verifier_archive
    bonne = tmp_path / "bonne.zip"
    with zipfile.ZipFile(bonne, "w") as z:
        for f in OBLIGATOIRES:
            z.writestr(f"projet-groupe1/{f}", "x")
    assert verifier_archive(bonne) == []
    mauvaise = tmp_path / "mauvaise.zip"
    with zipfile.ZipFile(mauvaise, "w") as z:
        for f in OBLIGATOIRES[1:]:
            z.writestr(f"projet-groupe1/{f}", "x")
        z.writestr("projet-groupe1/src/__pycache__/pricing.cpython-312.pyc", "x")
    assert sorted(verifier_archive(mauvaise)) == ["manquant : README.md", "à exclure : src/__pycache__/pricing.cpython-312.pyc"]
    remise = RACINE / "docs/remise/projet-groupe1-final.zip"
    if remise.exists():
        assert verifier_archive(remise) == []                       # l'archive de remise du dépôt est conforme
