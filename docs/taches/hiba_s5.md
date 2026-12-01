# Hiba — S5 : Delta du portefeuille dans Odoo

| | |
|---|---|
| Rôle de la semaine | Développeuse Odoo |
| Séance | 02/12/2026 ; Wilfried fusionne `prep/s5` dans `main` le mardi 01/12 ; ta PR doit être fusionnée avant la séance du mercredi 02/12 |
| Section à intégrer | `odoo_addons/cours_derives/models/option_greeks.py`, repères `▼ SECTION S5-hiba` et `▲ FIN SECTION S5-hiba` |
| Test dédié | `odoo_addons/cours_derives/tests/test_option_greeks.py (test_delta_du_portefeuille)` |
| Message de commit | `[Hiba] Delta du portefeuille dans Odoo (S5)` |
| Relecture de ta PR | Zineb |
| Rapporteur de la semaine | Fatima-ezzahraa |

## Finalité

**La tranche S5** : Intégration : le bouton Odoo déclenche l'IA, les tests passent (rattrapage des semaines 3 et 4 compris). Tout le reste de la tranche est déjà en place et vérifié ; il manque une section par membre, dont la tienne.

**Ta section** : Un portefeuille d'options se couvre avec un nombre d'actions égal à son Delta. `delta_total` somme les Delta des options, signés selon la position (acheteur +, vendeur −) et multipliés par la quantité ; il s'affiche dans le formulaire et la liste des portefeuilles.

## Ce que tu fais

1. Ouvre `odoo_addons/cours_derives/models/option_greeks.py` dans VS Code, sélectionne toutes les lignes situées **entre** `# ▼ SECTION S5-hiba` et `# ▲ FIN SECTION S5-hiba` (sans ces deux repères), puis Ctrl + / (Cmd + / sur Mac) : le « # » de tête disparaît. Garde les deux lignes repères.
2. Lance ton test : il était ignoré (« SKIPPED », avec la raison) tant que la section était commentée ; il doit maintenant passer (« PASSED »). Lance ensuite toute la suite.
3. Commite **à ton nom**, pousse ta branche, ouvre ta pull request et demande la relecture à Zineb. Après approbation, la PR est fusionnée (« Create a merge commit »).

```bash
git checkout main
git pull
git checkout -b hiba-s5
# décommenter la section S5-hiba (voir ci-dessus)
docker compose run --rm web odoo -d groupe1 -u cours_derives --test-tags /cours_derives --stop-after-init
# attendu : « 0 failed, 0 error(s) of 13 tests » ; ton test n'est plus ignoré
pytest                       # la suite Python reste verte
git add odoo_addons/cours_derives/models/option_greeks.py
git commit -m "[Hiba] Delta du portefeuille dans Odoo (S5)"
git push -u origin hiba-s5
gh pr create --base main --head hiba-s5 --title "[Hiba] Delta du portefeuille dans Odoo (S5)" --body "Section S5-hiba décommentée ; test Odoo vert ; suite complète verte."
```

Sans `gh` : sur GitHub, bouton « Compare & pull request », base `main`, même titre que le commit.

## Ce que tu dois savoir expliquer

1. **Quelle formule ?** Σ signe(position) × quantité × Delta. Pour 2 calls achetés et 1 put vendu (S = K = 100) : 2 × 0,6368 + 0,3632 = 1,6368.
2. **Que signifie 1,6368 ?** Le portefeuille gagne environ 1,64 quand l'action monte de 1 : pour le couvrir, il faut vendre 1,64 action.
3. **Pourquoi `@api.depends('option_ids.greeks_delta', ...)` et `store=True` ?** Le Delta total se recalcule dès qu'une option change ; stocké, il peut être trié, filtré et affiché dans la liste.
4. **Pourquoi la ligne `rec.delta_total = 0.0` avant la section ?** Odoo exige qu'une méthode de calcul affecte toujours le champ ; sans valeur par défaut, l'enregistrement échouerait.

## Liberté encadrée

L'essentiel est fait. Tu peux raffiner **à l'intérieur de ta section** (noms, commentaires, formulation, une phrase de plus) tant que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante sera fusionnée par-dessus, et une modification ailleurs créerait un conflit.
