# Fatima-ezzahraa — S6 : Relecture croisée des chiffres du rapport

| | |
|---|---|
| Rôle de la semaine | Qualité et intégration |
| Séance | 09/12/2026 ; Wilfried fusionne `prep/s6` dans `main` le mercredi 02/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 08/12 au soir |
| Section à intégrer | `tools/verifier_rapport.py`, repères `▼ SECTION S6-fatima` et `▲ FIN SECTION S6-fatima` |
| Test dédié | `tests/test_verifier_rapport.py::test_verifier_chiffres_rapport` |
| Message de commit | `[Fatima-ezzahraa] Relecture croisée des chiffres du rapport (S6)` |
| Relecture de ta PR | Wilfried |
| Rapporteur de la semaine | Wilfried |

## Finalité

**La tranche S6** : Tests et rédaction : module finalisé, rapport à 80 %, Gantt inclus. Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Règle du projet : aucun chiffre de mémoire. `verifier_chiffres_rapport` compare chaque chiffre des tableaux de résultats du rapport (sections 3.4 et 5.3) aux CSV écrits par les notebooks, arrondis à 4 décimales.

## Ce que tu fais

1. Ouvre `tools/verifier_rapport.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S6-fatima` et `# ▲ FIN SECTION S6-fatima` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Wilfried. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b fatima-ezzahraa-s6
# décommenter la section S6-fatima (voir ci-dessus)
pytest tests/test_verifier_rapport.py::test_verifier_chiffres_rapport -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/verifier_rapport.py
git commit -m "[Fatima-ezzahraa] Relecture croisée des chiffres du rapport (S6)"
git push -u origin fatima-ezzahraa-s6
gh pr create --base main --head fatima-ezzahraa-s6 --title "[Fatima-ezzahraa] Relecture croisée des chiffres du rapport (S6)" --body "Section S6-fatima décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que compare la fonction ?** Les RMSE et QLIKE du tableau 5.3 avec `docs/figures/resultats_ia.csv`, et les prix et Delta du tableau 3.4 avec `resultats_aapl.csv`.
2. **Comment le test montre-t-il qu'elle fonctionne ?** Il recopie le rapport en remplaçant 0,1159 par 0,1150 : la fonction trouve exactement cet écart.
3. **Pourquoi formater les nombres avec une virgule et un signe moins typographique ?** C'est l'écriture du rapport (0,1159 ; −0,4735) : on compare des textes identiques.
4. **Que faire si un écart apparaît ?** Corriger le rapport à partir de la sortie exécutée, jamais l'inverse.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
