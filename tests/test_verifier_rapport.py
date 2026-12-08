"""Section S6-fatima : les chiffres des tableaux du rapport sont ceux des sorties exécutées."""
import shutil

from sections import RACINE, exiger_section


def test_verifier_chiffres_rapport(tmp_path):
    exiger_section("tools/verifier_rapport.py", "S6-fatima", "docs/taches/fatima-ezzahraa_s6.md")
    from verifier_rapport import verifier_chiffres_rapport
    assert verifier_chiffres_rapport() == []                          # le rapport du dépôt est conforme
    for f in ("05_ia.md", "03_donnees_python.md"):
        shutil.copy(RACINE / "docs/rapport" / f, tmp_path / f)
    texte = (tmp_path / "05_ia.md").read_text(encoding="utf-8")
    (tmp_path / "05_ia.md").write_text(texte.replace("**0,1159**", "**0,1150**", 1), encoding="utf-8")
    ecarts = verifier_chiffres_rapport(tmp_path, RACINE / "docs/figures")
    assert len(ecarts) == 1 and "V1 LSTM RMSE" in ecarts[0]           # le chiffre recopié de travers est trouvé
