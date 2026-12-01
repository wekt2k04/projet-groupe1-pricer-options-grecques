# 6. Tests et qualité

| Niveau | Fichiers | Contenu | Tests |
|---|---|---|---|
| Code financier | `tests/test_pricing.py` | valeur de référence, identité avec le code du guide, différences finies, équation de Black-Scholes, parité sur 243 combinaisons, cas limites, entrées invalides, vectorisation, unités, Grecques numériques | 21 |
| Données | `tests/test_data.py` | source yfinance, repli CSV, erreur explicite sans CSV, rendements et volatilités, taux continu, séances clôturées, sans réseau | 6 |
| IA | `tests/test_ml.py` | cible sans fuite, découpage chronologique, références, métriques, test de Diebold-Mariano, LSTM NumPy identique à Keras, export et prévision | 10 |
| Outils et rapport | `tests/test_qualite.py`, `test_verifier_rapport.py`, `test_verifier_archive.py`, `test_prevision_du_jour.py`, `test_valeurs_reference.py`, `test_demo_odoo.py`, `test_rapport_*.py` | contrôle de pricer, relecture des chiffres du rapport, archive de remise, prévision du jour, annexe de référence, script de démonstration, cohérence du rapport avec le README et le Gantt | 9 |
| Odoo | `odoo_addons/cours_derives/tests/` (`TransactionCase`) | Grecques de référence du call et du put, parité, entrées non arrondies, recalcul quand le spot change, prix avec σ prédite, bouton « Calculer », contrainte, Delta du portefeuille, courbe Delta(S), bouton de prévision (sans série, série trop courte, prévision et prix côte à côte) | 14 |

Total : 46 tests pytest et 14 tests Odoo, tous réussis. Commandes : `pytest` à la racine ; `docker compose run --rm web odoo -d g1_tests -u cours_derives --test-tags /cours_derives --stop-after-init`. Chaque section intégrée par un membre a son test dédié (`docs/taches/README.md`) : il est ignoré, avec sa raison, tant que la section est commentée, et il vérifie un résultat connu dès qu'elle est intégrée.

**Un test doit pouvoir échouer.** On l'a vérifié en cassant volontairement une formule dans une copie du code :

| Erreur introduite | Tests en échec |
|---|---|
| Vega calculé avec `T` au lieu de `√T` | 5 tests sur 21 de `test_pricing.py` (identité avec le code du guide, différences finies pour le call et le put, Grecques numériques) et le contrôle `tools/qualite.py` |
| Signe du terme `rK·e^(−rT)·N(d2)` inversé dans le Theta du call | 4 tests sur 21 (identité avec le guide, différences finies, équation de Black-Scholes, Grecques numériques) et le contrôle `tools/qualite.py` |

La première erreur est invisible sur le cas de référence, puisque `T = 1` donne `T = √T` : seuls les tests sur d'autres maturités la détectent. C'est l'intérêt de tester sur une grille de paramètres plutôt que sur un seul exemple. Le contrôle `tools/qualite.py`, que les groupes 4, 5, 6, 7 et 9 peuvent appliquer à leur propre code, repose sur la même idée : il compare les Grecques aux dérivées numériques des prix sur une grille, et détecte cette erreur.

**Bogues trouvés en faisant tourner le code dans Odoo** (corrigés, voir section 4.2) : sélecteur de vue refusé par Odoo 17, ordre de chargement des vues sur une base neuve, et arrondi des entrées à l'enregistrement (maturité, puis `r` et `sigma` hérités du TP 0). Le premier arrondi a été révélé par le test Odoo de la parité call-put ; pour le second, un test dédié (« entrées non arrondies ») a été écrit, vérifié en échec sans le correctif, puis en succès avec.

**Relecture des chiffres.** `tools/verifier_rapport.py` compare chaque chiffre des tableaux de résultats du rapport (sections 3.4 et 5.3) aux sorties des notebooks : aucun écart. Les tests du chapitre 7 vérifient de même le tableau des rôles contre le README et le bilan du Gantt contre son fichier source ; ils ont trouvé une erreur de décompte des tâches en retard, corrigée avant publication.

**Discipline.** Toute modification passe par une branche et une pull request relue par un autre membre ; un nom absent de l'historique Git entraîne une note individuelle (guide, §3.2).
