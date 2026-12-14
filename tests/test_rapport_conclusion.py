"""Section S7-zineb : la conclusion (7.4) cite les résultats exécutés et le bilan final du Gantt."""
import csv
import re

from sections import RACINE, contenu_section, exiger_section
from test_rapport_gantt import MOTIF, bilan_gantt


def test_conclusion():
    exiger_section("docs/rapport/07_gestion_projet.md", "S7-zineb", "docs/taches/zineb_s7.md")
    texte = contenu_section("docs/rapport/07_gestion_projet.md", "S7-zineb")
    assert "10,4506" in texte                                         # pricer : cas de référence du cours
    with open(RACINE / "docs/figures/resultats_ia.csv", encoding="utf-8") as f:
        lstm_v1 = next(l for l in csv.DictReader(f) if l["variante"] == "V1" and l["modèle"] == "LSTM")
    assert f"{float(lstm_v1['RMSE']):.4f}".replace(".", ",") in texte  # IA : RMSE du LSTM (V1) sur le test
    trouve = re.search(MOTIF, texte)
    assert trouve and tuple(int(x) for x in trouve.groups()) == bilan_gantt(7)   # bilan final du Gantt
