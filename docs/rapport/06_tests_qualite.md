# 6. Tests et qualité

| Niveau | Fichiers | Contenu | Tests |
|---|---|---|---|
| Code financier | `tests/test_pricing.py` | valeur de référence, identité avec le code du guide, différences finies, équation de Black-Scholes, parité sur 243 combinaisons, cas limites, entrées invalides, vectorisation, unités | 20 |
| Données | `tests/test_data.py` | source yfinance, repli CSV, erreur explicite sans CSV, rendements et volatilités, taux continu, séances clôturées, sans réseau | 6 |
| IA | `tests/test_ml.py` | cible sans fuite, découpage chronologique, références, métriques, LSTM NumPy identique à Keras, export et prévision | 9 |
| Outils et rapport | `tests/test_qualite.py`, `tests/test_rapport_organisation.py` | contrôle de pricer, cohérence du rapport avec le README | 2 |
| Odoo | `odoo_addons/cours_derives/tests/` (`TransactionCase`) | Grecques de référence du call et du put, parité, recalcul quand le spot change, prix avec σ prédite, bouton « Calculer », contrainte, Delta du portefeuille, courbe Delta(S), bouton de prévision (sans série, série trop courte, prévision et prix côte à côte) | 13 |

Total : 37 tests pytest et 13 tests Odoo, tous réussis. Commandes : `pytest` à la racine ; `docker compose run --rm web odoo -d g1_tests -u cours_derives --test-tags /cours_derives --stop-after-init`. Chaque section intégrée par un membre a son test dédié (`docs/taches/README.md`) : il est ignoré, avec sa raison, tant que la section est commentée, et il vérifie un résultat connu dès qu'elle est intégrée.

**Un test doit pouvoir échouer.** On l'a vérifié en cassant volontairement une formule dans une copie du code :

| Erreur introduite | Tests en échec |
|---|---|
| Vega calculé avec `T` au lieu de `√T` | 4 tests sur 20 de `test_pricing.py` (identité avec le code du guide, différences finies, pour le call et le put) et le contrôle `tools/qualite.py` |
| Signe du terme `rK·e^(−rT)·N(d2)` inversé dans le Theta du call | 3 tests sur 20 (identité avec le guide, différences finies, équation de Black-Scholes) et le contrôle `tools/qualite.py` |

La première erreur est invisible sur le cas de référence, puisque `T = 1` donne `T = √T` : seuls les tests sur d'autres maturités la détectent. C'est l'intérêt de tester sur une grille de paramètres plutôt que sur un seul exemple. Le contrôle `tools/qualite.py`, que les groupes 4, 5, 6, 7 et 9 peuvent appliquer à leur propre code, repose sur la même idée : il compare les Grecques aux dérivées numériques des prix sur une grille, et détecte cette erreur.

**Bogues trouvés en faisant tourner le code dans Odoo** (corrigés, voir section 4.2) : sélecteur de vue refusé par Odoo 17, ordre de chargement des vues sur une base neuve, et arrondi de la maturité à l'enregistrement, révélé par le test Odoo de la parité call-put : la précision de l'affichage avait été réglée sur le champ lui-même, ce qui arrondissait la valeur enregistrée.

**Discipline.** Toute modification passe par une branche et une pull request relue par un autre membre ; un nom absent de l'historique Git entraîne une note individuelle (guide, §3.2).
