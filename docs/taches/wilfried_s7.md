# Wilfried — S7 : Annexe A : valeurs de référence pour les autres groupes

| | |
|---|---|
| Rôle de la semaine | Quant / data |
| Séance | 16/12/2026 ; Wilfried fusionne `prep/s7` dans `main` le mercredi 09/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 15/12 au soir |
| Section à intégrer | `tools/valeurs_reference.py`, repères `▼ SECTION S7-wilfried` et `▲ FIN SECTION S7-wilfried` |
| Test dédié | `tests/test_valeurs_reference.py::test_table_reference` |
| Message de commit | `[Wilfried] Annexe des valeurs de référence (S7)` |
| Relecture de ta PR | Zineb |
| Rapporteur de la semaine | Zineb |

## Finalité

**La tranche S7** : Livrables finaux : rapport complet avec Gantt réalisé, archive de remise, démonstration (remise et soutenance les 22-23/12). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Les groupes 4, 5, 6, 7 et 9 réutilisent `bs_price` et `greeks`. `table_reference` produit le tableau de l'annexe A (prix et Grecques sur quatre cas) qui leur permet de vérifier leur intégration.

## Ce que tu fais

1. Ouvre `tools/valeurs_reference.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S7-wilfried` et `# ▲ FIN SECTION S7-wilfried` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Zineb. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b wilfried-s7
# décommenter la section S7-wilfried (voir ci-dessus)
pytest tests/test_valeurs_reference.py::test_table_reference -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/valeurs_reference.py
git commit -m "[Wilfried] Annexe des valeurs de référence (S7)"
git push -u origin wilfried-s7
gh pr create --base main --head wilfried-s7 --title "[Wilfried] Annexe des valeurs de référence (S7)" --body "Section S7-wilfried décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **À quoi sert l'annexe ?** Un groupe qui appelle notre pricer compare ses sorties à ce tableau : mêmes unités, mêmes valeurs.
2. **Comment le test vérifie-t-il le tableau ?** Il retrouve le cas du cours (10,4506 ; 0,6368 ; 5,5735) et vérifie la parité call-put sur chaque cas : C − P = S − K·e^(−rT).
3. **Quelles unités ?** T en années, r continu, σ annualisée ; Theta par an, Vega pour 1,00 de σ, Rho pour 1,00 de r.
4. **Comment régénérer l'annexe ?** `python tools/valeurs_reference.py` réécrit `docs/rapport/08_annexe_valeurs_reference.md`.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
