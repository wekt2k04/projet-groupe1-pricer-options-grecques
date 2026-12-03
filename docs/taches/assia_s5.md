# Assia — S5 : Jeu de données V1 : cible strictement future

| | |
|---|---|
| Rôle de la semaine | Ingénieure IA |
| Séance | 02/12/2026 ; Wilfried fusionne `prep/s5` dans `main` le mardi 01/12 ; ta PR doit être fusionnée avant la séance du mercredi 02/12 |
| Section à intégrer | `src/ml.py`, repères `▼ SECTION S5-assia` et `▲ FIN SECTION S5-assia` |
| Test dédié | `tests/test_ml.py::test_v1_cible_strictement_future` |
| Message de commit | `[Assia] Jeu de données V1 sans fuite pour le LSTM (S5)` |
| Relecture de ta PR | Wilfried |
| Rapporteur de la semaine | Fatima-ezzahraa |

## Finalité

**La tranche S5** : Intégration : le bouton Odoo déclenche l'IA, les tests passent (rattrapage des semaines 3 et 4 compris). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le LSTM apprend à prévoir la volatilité des 5 jours suivants à partir des 30 derniers rendements. `make_dataset_v1` construit les couples (entrée, cible) sans fuite : la cible n'utilise que des rendements postérieurs à la fenêtre d'entrée. C'est la variante exportée vers Odoo.

## Ce que tu fais

1. Ouvre `src/ml.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S5-assia` et `# ▲ FIN SECTION S5-assia` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Wilfried. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b assia-s5
# décommenter la section S5-assia (voir ci-dessus)
pytest tests/test_ml.py::test_v1_cible_strictement_future -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add src/ml.py
git commit -m "[Assia] Jeu de données V1 sans fuite pour le LSTM (S5)"
git push -u origin assia-s5
gh pr create --base main --head assia-s5 --title "[Assia] Jeu de données V1 sans fuite pour le LSTM (S5)" --body "Section S5-assia décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Quelle différence entre V0 et V1 ?** V0 (guide) prévoit la volatilité sur 5 jours du lendemain : elle partage 4 rendements sur 5 avec la dernière entrée, donc la persistance gagne mécaniquement. V1 prévoit la volatilité des 5 jours suivants, sans aucun chevauchement.
2. **Comment le test prouve-t-il l'absence de fuite ?** Il multiplie par 10 toute la fenêtre d'entrée d'une séquence : la cible ne change pas, donc elle ne dépend que du futur.
3. **Pourquoi un découpage chronologique 70 / 15 / 15 et une purge ?** Un découpage aléatoire mettrait du futur dans l'entraînement. La purge retire les 5 dernières séquences du train et de la validation, dont la cible déborde sur la période suivante.
4. **Le LSTM bat-il le GARCH ?** Il a la plus faible RMSE en V1 (0,1159 contre 0,1229), mais l'écart n'est pas significatif, et le GARCH est meilleur selon la QLIKE (0,524 contre 0,633).

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
