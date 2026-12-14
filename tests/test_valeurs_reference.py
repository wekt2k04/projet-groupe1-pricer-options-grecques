"""Section S7-wilfried : l'annexe des valeurs de référence contient le cas du cours et respecte la parité."""
import math
import re

import pytest

from sections import RACINE, exiger_section


def _nombre(texte):
    return float(texte.replace(",", ".").replace("−", "-"))


def test_table_reference():
    exiger_section("tools/valeurs_reference.py", "S7-wilfried", "docs/taches/wilfried_s7.md")
    from valeurs_reference import CAS, table_reference
    lignes = [l for l in table_reference().splitlines() if re.match(r"\| \d", l)]
    assert len(lignes) == 2 * len(CAS)
    call, put = lignes[0], lignes[1]
    assert "| call | 10,4506 | 0,6368 |" in call and "| put | 5,5735 | −0,3632 |" in put
    for c, p in zip(lignes[::2], lignes[1::2]):                      # parité call-put sur chaque cas
        S, K, T, r = (_nombre(x) for x in c.split("|")[1:5])
        C, P = _nombre(c.split("|")[7]), _nombre(p.split("|")[7])
        assert C - P == pytest.approx(S - K * math.exp(-r * T), abs=2e-4)
    annexe = (RACINE / "docs/rapport/08_annexe_valeurs_reference.md").read_text(encoding="utf-8")
    assert table_reference() in annexe                                # l'annexe du rapport est à jour
