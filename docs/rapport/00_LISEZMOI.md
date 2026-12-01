# Rapport : mode d'emploi

Une section par fichier (`01_introduction.md` à `08_annexe_valeurs_reference.md`) ; les figures viennent de `docs/figures/`, `docs/captures/` et `docs/gantt/`.

- Assembler le PDF : `python tools/build_rapport.py` → `docs/rapport/rapport_final.pdf` (pandoc et xelatex requis).
- Régénérer l'annexe A : `python tools/valeurs_reference.py`.
- Vérifier les chiffres : `python tools/verifier_rapport.py` (chaque chiffre des tableaux de résultats doit être celui des sorties exécutées des notebooks).

Règle : tout chiffre vient d'une sortie exécutée (notebook, test, Odoo), jamais de mémoire. Une section entourée de `<!--` et `-->` est une section encore à intégrer (`docs/taches/`) : elle n'apparaît pas dans le PDF.
