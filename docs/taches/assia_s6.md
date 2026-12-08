# Assia — S6 : Test de Diebold-Mariano

| | |
|---|---|
| Rôle de la semaine | Ingénieure IA |
| Séance | 09/12/2026 ; Wilfried fusionne `prep/s6` dans `main` le mercredi 02/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 08/12 au soir |
| Section à intégrer | `src/ml.py`, repères `▼ SECTION S6-assia` et `▲ FIN SECTION S6-assia` |
| Test dédié | `tests/test_ml.py::test_diebold_mariano` |
| Message de commit | `[Assia] Test de Diebold-Mariano (S6)` |
| Relecture de ta PR | Zineb |
| Rapporteur de la semaine | Wilfried |

## Finalité

**La tranche S6** : Tests et rédaction : module finalisé, rapport à 80 %, Gantt inclus. Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Une RMSE plus faible sur une seule période de test peut être due au hasard. Le test de Diebold-Mariano dit si l'écart entre deux prévisions est significatif ; le notebook 03 l'applique au LSTM contre la persistance, l'EWMA et le GARCH.

## Ce que tu fais

1. Ouvre `src/ml.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S6-assia` et `# ▲ FIN SECTION S6-assia` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Zineb. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b assia-s6
# décommenter la section S6-assia (voir ci-dessus)
pytest tests/test_ml.py::test_diebold_mariano -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add src/ml.py
git commit -m "[Assia] Test de Diebold-Mariano (S6)"
git push -u origin assia-s6
gh pr create --base main --head assia-s6 --title "[Assia] Test de Diebold-Mariano (S6)" --body "Section S6-assia décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que teste Diebold-Mariano ?** L'égalité des pertes moyennes de deux prévisions sur les mêmes dates : d_t = (y − a)² − (y − b)², puis la moyenne de d divisée par son écart-type.
2. **Pourquoi une variance de Newey-West à 4 retards ?** Les cibles sur 5 jours se chevauchent : les erreurs successives sont corrélées, ce que la variance ordinaire ignorerait.
3. **Que donnent les résultats ?** LSTM contre persistance : statistique −2,947, p = 0,003, écart significatif. Contre l'EWMA (p = 0,519) et le GARCH (p = 0,311) : pas d'écart significatif.
4. **Que signifie une statistique négative ?** Que la première prévision (le LSTM) a la plus faible erreur quadratique moyenne.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
