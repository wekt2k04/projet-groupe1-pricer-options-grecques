# Fatima-ezzahraa — S7 : Contrôle de l'archive de remise

| | |
|---|---|
| Rôle de la semaine | Qualité et intégration |
| Séance | 16/12/2026 ; Wilfried fusionne `prep/s7` dans `main` le mercredi 09/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 15/12 au soir |
| Section à intégrer | `tools/verifier_archive.py`, repères `▼ SECTION S7-fatima` et `▲ FIN SECTION S7-fatima` |
| Test dédié | `tests/test_verifier_archive.py::test_verifier_archive` |
| Message de commit | `[Fatima-ezzahraa] Contrôle de l'archive de remise (S7)` |
| Relecture de ta PR | Assia |
| Rapporteur de la semaine | Zineb |

## Finalité

**La tranche S7** : Livrables finaux : rapport complet avec Gantt réalisé, archive de remise, démonstration (remise et soutenance les 22-23/12). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le code zippé est un livrable de la S7. `verifier_archive` vérifie que l'archive contient ce qu'exige le guide (code, tests, notebooks, module Odoo, rapport avec Gantt) et rien de ce qu'il faut exclure (environnements, caches, modèles Keras).

## Ce que tu fais

1. Ouvre `tools/verifier_archive.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S7-fatima` et `# ▲ FIN SECTION S7-fatima` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Assia. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b fatima-ezzahraa-s7
# décommenter la section S7-fatima (voir ci-dessus)
pytest tests/test_verifier_archive.py::test_verifier_archive -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/verifier_archive.py
git commit -m "[Fatima-ezzahraa] Contrôle de l'archive de remise (S7)"
git push -u origin fatima-ezzahraa-s7
gh pr create --base main --head fatima-ezzahraa-s7 --title "[Fatima-ezzahraa] Contrôle de l'archive de remise (S7)" --body "Section S7-fatima décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que vérifie la fonction ?** La présence des fichiers obligatoires (annexe A du guide, rapport final, Gantt) et l'absence de `.venv/`, `__pycache__/`, caches, `.keras`, `.h5` et archives imbriquées.
2. **Comment le test le prouve-t-il ?** Une archive complète est conforme ; une archive sans README et avec un `.pyc` donne exactement ces deux problèmes ; l'archive de remise du dépôt est conforme.
3. **Comment régénérer l'archive ?** Après la fusion de toutes les PR : `python tools/build_archive.py`, puis `python tools/verifier_archive.py docs/remise/projet-groupe1-final.zip`.
4. **Pourquoi un dossier racine dans l'archive ?** À l'extraction, tout arrive dans `projet-groupe1/` au lieu de se répandre dans le dossier courant.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
