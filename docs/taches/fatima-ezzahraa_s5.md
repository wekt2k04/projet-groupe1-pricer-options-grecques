# Fatima-ezzahraa — S5 : Contrôle automatique d'un pricer

| | |
|---|---|
| Rôle de la semaine | Qualité et intégration |
| Séance | 02/12/2026 ; Wilfried fusionne `prep/s5` dans `main` le mardi 01/12 ; ta PR doit être fusionnée avant la séance du mercredi 02/12 |
| Section à intégrer | `tools/qualite.py`, repères `▼ SECTION S5-fatima` et `▲ FIN SECTION S5-fatima` |
| Test dédié | `tests/test_qualite.py::test_verifier_pricer` |
| Message de commit | `[Fatima-ezzahraa] Contrôle automatique d'un pricer (S5)` |
| Relecture de ta PR | Hiba |
| Rapporteur de la semaine | Fatima-ezzahraa (toi) |

## Finalité

**La tranche S5** : Intégration : le bouton Odoo déclenche l'IA, les tests passent (rattrapage des semaines 3 et 4 compris). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Notre pricer est réutilisé par les groupes 4, 5, 6, 7 et 9. `verifier_pricer(bs_price, greeks)` contrôle n'importe quel pricer : valeurs du cours, parité call-put sur une grille, et cohérence des Grecques avec les dérivées numériques de ses propres prix. Une liste vide signifie « conforme ».

## Ce que tu fais

1. Ouvre `tools/qualite.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S5-fatima` et `# ▲ FIN SECTION S5-fatima` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Hiba. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b fatima-ezzahraa-s5
# décommenter la section S5-fatima (voir ci-dessus)
pytest tests/test_qualite.py::test_verifier_pricer -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add tools/qualite.py
git commit -m "[Fatima-ezzahraa] Contrôle automatique d'un pricer (S5)"
git push -u origin fatima-ezzahraa-s5
gh pr create --base main --head fatima-ezzahraa-s5 --title "[Fatima-ezzahraa] Contrôle automatique d'un pricer (S5)" --body "Section S5-fatima décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Que vérifie la fonction ?** Le cas du cours (call 10,4506, put 5,5735 et leurs Grecques), la parité call-put sur 6 combinaisons, et chaque Grecque contre la dérivée numérique du prix (différences centrées).
2. **Pourquoi une grille, et pas seulement le cas du cours ?** Une erreur comme Vega calculé avec T au lieu de √T est invisible à T = 1 : seule une autre maturité la révèle. Le test le démontre avec un pricer volontairement faux.
3. **Comment un autre groupe l'utilise-t-il ?** `from qualite import verifier_pricer` puis `verifier_pricer(leur_bs_price, leurs_greeks)` ; ou `python tools/qualite.py` pour notre pricer.
4. **Pourquoi une tolérance de 10⁻³ sur le cas du cours ?** Les valeurs du cours sont données à 4 décimales ; on accepte l'arrondi, pas une erreur de formule.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.

## Tu es rapporteur de la séance du 02/12/2026

Tu présentes le point d'avancement (10 minutes) et tu le remets au professeur : télécharge-le la veille de la séance, poste-le dans le groupe et dépose-le sur le Drive du professeur avant la séance. Il est prêt : `docs/avancement/S5_point_avancement.pdf` (sur GitHub : ouvrir le fichier, puis « Download raw file »), avec le rapport à l'état de la semaine (`docs/avancement/S5_rapport.pdf`) et le Gantt réalisé (`docs/avancement/S5_gantt_realise.png`). Relis-le avant la séance et vérifie que chaque membre a bien fusionné sa PR : le point d'avancement suppose les cinq sections intégrées.
