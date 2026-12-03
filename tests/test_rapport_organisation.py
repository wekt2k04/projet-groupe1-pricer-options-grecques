"""Section S5-zineb : le tableau des rôles du rapport (7.1) est celui du README, rotation comprise."""
import re

from sections import RACINE, contenu_section, exiger_section

PRENOMS = ("Wilfried", "Assia", "Fatima-ezzahraa", "Hiba", "Zineb")


def _roles(lignes, colonnes):
    roles = {}
    for l in lignes:
        cellules = [c.strip() for c in l.strip().strip("|").split("|")]
        for p in PRENOMS:
            if p.lower() in cellules[0].lower():
                roles[p] = tuple(cellules[c].lower() for c in colonnes)
    return roles


def test_organisation():
    exiger_section("docs/rapport/07_gestion_projet.md", "S5-zineb", "docs/taches/zineb_s5.md")
    section = contenu_section("docs/rapport/07_gestion_projet.md", "S5-zineb")
    readme = (RACINE / "README.md").read_text(encoding="utf-8").splitlines()
    attendu = _roles([l for l in readme if l.startswith("|") and "`" in l], (2, 3))
    obtenu = _roles([l for l in section.splitlines() if l.startswith("|")], (1, 2))
    assert set(attendu) == set(PRENOMS) and obtenu == attendu       # mêmes rôles, avant et après la rotation
    assert re.search(r"rotation", section, re.I) and re.search(r"commit", section, re.I)
