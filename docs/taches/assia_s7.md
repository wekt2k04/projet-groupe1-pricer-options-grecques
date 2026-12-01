# Assia — S7 : Prévision du jour pour la démonstration

| | |
|---|---|
| Rôle de la semaine | Ingénieure IA |
| Séance | 16/12/2026 ; Wilfried fusionne `prep/s7` dans `main` le mercredi 09/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 15/12 au soir |
| Section à intégrer | `tools/prevision_du_jour.py`, repères `▼ SECTION S7-assia` et `▲ FIN SECTION S7-assia` |
| Test dédié | `tests/test_prevision_du_jour.py::test_prevoir` |
| Message de commit | `[Assia] Prévision du jour pour la démonstration (S7)` |
| Relecture de ta PR | Fatima-ezzahraa |
| Rapporteur de la semaine | Zineb |

## Finalité

**La tranche S7** : Livrables finaux : rapport complet avec Gantt réalisé, archive de remise, démonstration (remise et soutenance les 22-23/12). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Pour la soutenance (et en plan B si Odoo ne répond pas), `prevoir` calcule hors d'Odoo ce que fait le bouton « Prédire la volatilité » : dernier cours, volatilité historique sur un an, volatilité prévue par le LSTM pour les 5 prochains jours.

## Ce que tu fais

1. Ouvre `tools/prevision_du_jour.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S7-assia` et `# ▲ FIN SECTION S7-assia` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Fatima-ezzahraa. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b assia-s7
# décommenter la section S7-assia (voir ci-dessus)
pytest tests/test_prevision_du_jour.py::test_prevoir -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/prevision_du_jour.py
git commit -m "[Assia] Prévision du jour pour la démonstration (S7)"
git push -u origin assia-s7
gh pr create --base main --head assia-s7 --title "[Assia] Prévision du jour pour la démonstration (S7)" --body "Section S7-assia décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que renvoie `prevoir` ?** La date et le dernier cours (27/11/2026, 358,54), la σ historique sur un an (24,97 %) et la σ prévue par le LSTM (20,38 %).
2. **Pourquoi le même résultat que le bouton Odoo et le notebook ?** Même fonction `predict_vol` (src/ml.py), mêmes poids, mêmes 30 derniers rendements : 0,203785 partout.
3. **Pourquoi deux prix côte à côte, et pas un « meilleur » prix ?** Le LSTM prévoit 5 jours de bourse ; l'option dure 30 jours : ce sont deux estimations à comparer.
4. **Pourquoi ne pas réentraîner le modèle dans Odoo ?** L'image Odoo n'a pas TensorFlow : on entraîne dans le notebook et Odoo ne fait que l'inférence en NumPy.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
