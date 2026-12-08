# Zineb — S6 : Rapport, section 7.2 : Gantt prévu contre réalisé

| | |
|---|---|
| Rôle de la semaine | Cheffe de projet |
| Séance | 09/12/2026 ; Wilfried fusionne `prep/s6` dans `main` le mercredi 02/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 08/12 au soir |
| Section à intégrer | `docs/rapport/07_gestion_projet.md`, repères `▼ SECTION S6-zineb` et `▲ FIN SECTION S6-zineb` |
| Test dédié | `tests/test_rapport_gantt.py::test_bilan_gantt_mi_parcours` |
| Message de commit | `[Zineb] Gantt prévu contre réalisé dans le rapport (S6)` |
| Relecture de ta PR | Fatima-ezzahraa |
| Rapporteur de la semaine | Wilfried |

## Finalité

**La tranche S6** : Tests et rédaction : module finalisé, rapport à 80 %, Gantt inclus. Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le Gantt réalisé est un livrable obligatoire. La section 7.2 présente les deux Gantt et le bilan chiffré à mi-décembre : tâches terminées, tâches achevées en retard, et leurs causes.

## Ce que tu fais

1. Ouvre `docs/rapport/07_gestion_projet.md`, repère `<!-- ▼ SECTION S6-zineb ... -->` et `<!-- ▲ FIN SECTION S6-zineb -->`, puis supprime seulement la ligne `<!--` qui suit le premier repère et la ligne `-->` qui précède le second. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Fatima-ezzahraa. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b zineb-s6
# décommenter la section S6-zineb (voir ci-dessus)
pytest tests/test_rapport_gantt.py::test_bilan_gantt_mi_parcours -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add docs/rapport/07_gestion_projet.md
git commit -m "[Zineb] Gantt prévu contre réalisé dans le rapport (S6)"
git push -u origin zineb-s6
gh pr create --base main --head zineb-s6 --title "[Zineb] Gantt prévu contre réalisé dans le rapport (S6)" --body "Section S6-zineb décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Quel est le bilan au 09/12 ?** 18 tâches terminées sur 21, dont 9 achevées après la semaine prévue.
2. **D'où vient le retard ?** Surtout des tâches prévues en S3 et S4 (extension Odoo, vues, LSTM), rattrapées en S5 : le module Odoo n'avait encore jamais été exécuté. Docker n'a été validé qu'en S2.
3. **Que vérifie ton test ?** Il recompte les tâches à partir de `docs/gantt/gantt_source.xlsx` et compare au texte de la section.
4. **Comment le Gantt réalisé est-il produit ?** Colonnes « réel » du fichier Excel, puis `python tools/build_gantt_realise.py`.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
