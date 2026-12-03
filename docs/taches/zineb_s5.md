# Zineb — S5 : Rapport, section 7.1 : organisation de l'équipe

| | |
|---|---|
| Rôle de la semaine | Cheffe de projet |
| Séance | 02/12/2026 ; Wilfried fusionne `prep/s5` dans `main` le mardi 01/12 ; ta PR doit être fusionnée avant la séance du mercredi 02/12 |
| Section à intégrer | `docs/rapport/07_gestion_projet.md`, repères `▼ SECTION S5-zineb` et `▲ FIN SECTION S5-zineb` |
| Test dédié | `tests/test_rapport_organisation.py::test_organisation` |
| Message de commit | `[Zineb] Organisation de l'équipe dans le rapport (S5)` |
| Relecture de ta PR | Assia |
| Rapporteur de la semaine | Fatima-ezzahraa |

## Finalité

**La tranche S5** : Intégration : le bouton Odoo déclenche l'IA, les tests passent (rattrapage des semaines 3 et 4 compris). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le guide évalue autant la démarche que le résultat. La section 7.1 décrit les rôles avant et après la rotation de la fin de la S4, et les règles suivies chaque semaine (points d'avancement, commits nominatifs, pull requests relues).

## Ce que tu fais

1. Ouvre `docs/rapport/07_gestion_projet.md`, repère `<!-- ▼ SECTION S5-zineb ... -->` et `<!-- ▲ FIN SECTION S5-zineb -->`, puis supprime seulement la ligne `<!--` qui suit le premier repère et la ligne `-->` qui précède le second. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Assia. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b zineb-s5
# décommenter la section S5-zineb (voir ci-dessus)
pytest tests/test_rapport_organisation.py::test_organisation -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add docs/rapport/07_gestion_projet.md
git commit -m "[Zineb] Organisation de l'équipe dans le rapport (S5)"
git push -u origin zineb-s5
gh pr create --base main --head zineb-s5 --title "[Zineb] Organisation de l'équipe dans le rapport (S5)" --body "Section S5-zineb décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Pourquoi une rotation des rôles ?** Le guide interdit un seul « codeur » et un seul « rédacteur » : à la fin de la S4, chacun prend un autre rôle, visible sur le Gantt.
2. **Comment prouve-t-on la contribution de chacun ?** Par les commits nominatifs `[Prénom] ...`, les pull requests relues par un autre membre et le tableau des tâches `docs/taches/README.md`.
3. **Que vérifie ton test ?** Que le tableau des rôles du rapport est exactement celui du README, avant et après la rotation.
4. **Qui présente chaque semaine ?** Un membre différent : Wilfried en S1, Assia en S2, Fatima-ezzahraa en S5, Hiba en S6, Zineb en S7.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
