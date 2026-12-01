# Hiba — S7 : Base de démonstration Odoo

| | |
|---|---|
| Rôle de la semaine | Développeuse Odoo |
| Séance | 16/12/2026 ; Wilfried fusionne `prep/s7` dans `main` le mercredi 09/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 15/12 au soir |
| Section à intégrer | `tools/demo_odoo.py`, repères `▼ SECTION S7-hiba` et `▲ FIN SECTION S7-hiba` |
| Test dédié | `tests/test_demo_odoo.py::test_script_demo` |
| Message de commit | `[Hiba] Base de démonstration Odoo (S7)` |
| Relecture de ta PR | Wilfried |
| Rapporteur de la semaine | Zineb |

## Finalité

**La tranche S7** : Livrables finaux : rapport complet avec Gantt réalisé, archive de remise, démonstration (remise et soutenance les 22-23/12). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : La démonstration en direct doit être sûre. `script_demo` écrit le script `odoo shell` qui crée la base de démonstration : options de référence, call AAPL relié à un an de cours réels, portefeuille.

## Ce que tu fais

1. Ouvre `tools/demo_odoo.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S7-hiba` et `# ▲ FIN SECTION S7-hiba` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Wilfried. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b hiba-s7
# décommenter la section S7-hiba (voir ci-dessus)
pytest tests/test_demo_odoo.py::test_script_demo -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/demo_odoo.py
git commit -m "[Hiba] Base de démonstration Odoo (S7)"
git push -u origin hiba-s7
gh pr create --base main --head hiba-s7 --title "[Hiba] Base de démonstration Odoo (S7)" --body "Section S7-hiba décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que crée le script ?** Le call et le put du cours (S = K = 100, T = 1, r = 5 %, σ = 20 %), un call AAPL à la monnaie à 30 jours relié à sa série de prix, et un portefeuille de 2 calls achetés et 1 put vendu.
2. **Pourquoi 253 prix ?** 253 clôtures donnent 252 rendements, soit un an de bourse : la σ historique de la série vaut 24,97 %.
3. **Comment le lancer ?** `python tools/demo_odoo.py | docker compose run --rm -T web odoo shell -d g1_demo --no-http` (création de la base : voir l'en-tête du fichier).
4. **Quel est le plan B ?** Les captures de `docs/captures/` et `python tools/prevision_du_jour.py`, qui redonne la prévision et les deux prix hors d'Odoo.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
