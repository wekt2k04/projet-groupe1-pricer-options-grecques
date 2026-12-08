# Hiba — S6 : Précision des entrées dans Odoo

| | |
|---|---|
| Rôle de la semaine | Développeuse Odoo |
| Séance | 09/12/2026 ; Wilfried fusionne `prep/s6` dans `main` le mercredi 02/12 après la séance ; ta PR doit être fusionnée au plus tard le mardi 08/12 au soir |
| Section à intégrer | `odoo_addons/cours_derives/models/option_greeks.py`, repères `▼ SECTION S6-hiba` et `▲ FIN SECTION S6-hiba` |
| Test dédié | `odoo_addons/cours_derives/tests/test_option_greeks.py (test_entrees_non_arrondies)` |
| Message de commit | `[Hiba] Précision des entrées r et sigma dans Odoo (S6)` |
| Relecture de ta PR | Assia |
| Rapporteur de la semaine | Wilfried |

## Finalité

**La tranche S6** : Tests et rédaction : module finalisé, rapport à 80 %, Gantt inclus. Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Le TP 0 déclare `r` et `sigma` avec 4 décimales : Odoo arrondit alors la valeur enregistrée, donc le prix (10,6005 au lieu de 10,5993 pour le call AAPL). La section porte ces champs à 6 décimales par `_inherit`.

## Ce que tu fais

1. Ouvre `odoo_addons/cours_derives/models/option_greeks.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S6-hiba` et `# ▲ FIN SECTION S6-hiba` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Assia. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b hiba-s6
# décommenter la section S6-hiba (voir ci-dessus)
docker compose run --rm web odoo -d groupe1 -u cours_derives --test-tags /cours_derives --stop-after-init
# attendu : « 0 failed, 0 error(s) of 14 tests » ; ton test n'est plus ignoré
pytest                       # la suite Python reste verte
git add odoo_addons/cours_derives/models/option_greeks.py
git commit -m "[Hiba] Précision des entrées r et sigma dans Odoo (S6)"
git push -u origin hiba-s6
gh pr create --base main --head hiba-s6 --title "[Hiba] Précision des entrées r et sigma dans Odoo (S6)" --body "Section S6-hiba décommentée ; test Odoo vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Pourquoi `digits` change-t-il le prix ?** Odoo arrondit un champ Float à l'écriture selon `digits` : σ = 0,249673 devient 0,2497 et r = 0,040691 devient 0,0407 avant le calcul.
2. **Comment le test le prouve-t-il ?** Il crée l'option AAPL et compare le prix enregistré au prix calculé par Python : il échoue sans la section, réussit avec.
3. **Pourquoi redéfinir le champ dans l'extension ?** `_inherit` permet de changer un attribut d'un champ du TP 0 sans recopier le modèle ; on ne touche pas au code du TP 0.
4. **Et la maturité T ?** Pour T, la précision d'affichage est réglée dans la vue (`digits` sur le champ de la vue), ce qui n'arrondit pas la valeur stockée.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
