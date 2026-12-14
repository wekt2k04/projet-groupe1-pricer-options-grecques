"""Section S7-hiba : le script de démonstration Odoo est valide et reprend les données du dépôt."""
import json
import re

from sections import RACINE, exiger_section


def test_script_demo():
    exiger_section("tools/demo_odoo.py", "S7-hiba", "docs/taches/hiba_s7.md")
    from demo_odoo import script_demo
    script = script_demo()
    compile(script, "script_demo", "exec")                           # syntaxe Python valide pour odoo shell
    p = json.loads((RACINE / "docs/figures/parametres_aapl.json").read_text(encoding="utf-8"))
    assert f"K={round(p['S0'])}.0" in script and f"r={p['r']:.6f}" in script
    assert '"[démo] Référence du cours : call"' in script and "action_calculer()" in script
    prix = re.search(r'"prices": "([^"]+)"', script).group(1).split(", ")
    assert len(prix) == 253                                           # 252 rendements : un an de bourse
