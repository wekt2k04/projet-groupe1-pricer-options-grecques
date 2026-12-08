"""Section S6-zineb : le bilan chiffré du Gantt (7.2) est celui du fichier source du Gantt."""
import re

from openpyxl import load_workbook

from sections import RACINE, contenu_section, exiger_section


def bilan_gantt(semaine):
    """(tâches terminées au plus tard la semaine donnée, nombre total de tâches, dont achevées en retard)."""
    ws = load_workbook(RACINE / "docs/gantt/gantt_source.xlsx")["Gantt"]
    total = terminees = retard = 0
    for ligne in ws.iter_rows(min_row=5, max_row=25, values_only=True):
        if not ligne[0]:
            continue
        total += 1
        fin_prevue, fin_reelle, statut = ligne[5], ligne[8], ligne[9]
        if statut == "Terminé" and isinstance(fin_reelle, (int, float)) and fin_reelle <= semaine:
            terminees += 1
            retard += fin_reelle > fin_prevue
    return terminees, total, retard


MOTIF = r"\*\*(\d+) tâches terminées sur (\d+)\*\*, dont \*\*(\d+) achevées après la semaine prévue\*\*"


def test_bilan_gantt_mi_parcours():
    exiger_section("docs/rapport/07_gestion_projet.md", "S6-zineb", "docs/taches/zineb_s6.md")
    texte = contenu_section("docs/rapport/07_gestion_projet.md", "S6-zineb")
    trouve = re.search(MOTIF, texte)
    assert trouve, "phrase de bilan absente : « **N tâches terminées sur T**, dont **R achevées après la semaine prévue** »"
    assert tuple(int(x) for x in trouve.groups()) == bilan_gantt(6)
    assert "gantt_realise.png" in texte and "gantt_previsionnel.png" in texte
