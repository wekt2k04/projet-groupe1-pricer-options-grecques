# Wilfried — S6 : Grecques par différences finies

| | |
|---|---|
| Rôle de la semaine | Quant / data |
| Séance | 09/12/2026 ; Wilfried fusionne `prep/s6` dans `main` le mercredi 02/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 08/12 au soir |
| Section à intégrer | `src/pricing.py`, repères `▼ SECTION S6-wilfried` et `▲ FIN SECTION S6-wilfried` |
| Test dédié | `tests/test_pricing.py::test_grecques_numeriques_identiques_aux_analytiques` |
| Message de commit | `[Wilfried] Grecques par différences finies (S6)` |
| Relecture de ta PR | Hiba |
| Rapporteur de la semaine | Wilfried (toi) |

## Finalité

**La tranche S6** : Tests et rédaction : module finalisé, rapport à 80 %, Gantt inclus. Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le guide demande de valider les Grecques par différences finies. `grecques_numeriques` les calcule à partir des seuls prix, par différences centrées ; elle sert à vérifier notre implémentation analytique et celle des groupes qui réutilisent le pricer.

## Ce que tu fais

1. Ouvre `src/pricing.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S6-wilfried` et `# ▲ FIN SECTION S6-wilfried` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Hiba. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b wilfried-s6
# décommenter la section S6-wilfried (voir ci-dessus)
pytest tests/test_pricing.py::test_grecques_numeriques_identiques_aux_analytiques -v        # « SKIPPED » avant, « PASSED » après
pytest                       # toute la suite reste verte
git add src/pricing.py
git commit -m "[Wilfried] Grecques par différences finies (S6)"
git push -u origin wilfried-s6
gh pr create --base main --head wilfried-s6 --title "[Wilfried] Grecques par différences finies (S6)" --body "Section S6-wilfried décommentée ; test ciblé vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Quelles formules ?** Delta ≈ (V(S+h) − V(S−h)) / 2h ; Gamma ≈ (V(S+h) − 2V(S) + V(S−h)) / h² ; même schéma pour Vega (σ) et Rho (r) ; Theta = −∂V/∂T.
2. **Pourquoi Theta = −∂V/∂T ?** Le temps qui passe réduit la maturité restante T : la variation de valeur par unité de temps écoulé est l'opposé de la dérivée par rapport à T.
3. **Pourquoi des différences centrées ?** L'erreur est en h² au lieu de h : avec h = 10⁻⁴, l'écart relatif aux Grecques analytiques reste sous 10⁻⁴ sur toute la grille du test.
4. **Pourquoi un pas relatif pour S (h × S) ?** Un pas absolu fixe serait trop grand pour un spot faible et trop petit pour un spot élevé.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.

## Tu es rapporteur de la séance du 09/12/2026

Tu présentes le point d'avancement (10 minutes) et tu le remets au professeur : télécharge-le la veille de la séance, poste-le dans le groupe et dépose-le sur le Drive du professeur avant la séance. Il est prêt : `docs/avancement/S6_point_avancement.pdf` (sur GitHub : ouvrir le fichier, puis « Download raw file »), avec le rapport à l'état de la semaine (`docs/avancement/S6_rapport.pdf`) et le Gantt réalisé (`docs/avancement/S6_gantt_realise.png`). Relis-le avant la séance et vérifie que chaque membre a bien fusionné sa PR : le point d'avancement suppose les cinq sections intégrées.
