# Point d'avancement S5 — Groupe 1 · Pricer d'options et Grecques

Séance du 02/12/2026. Présentation : 10 minutes, par Fatima-ezzahraa (qualité et intégration). Pièces jointes : rapport à l'état de la semaine (`docs/avancement/S5_rapport.pdf`), Gantt réalisé (`docs/avancement/S5_gantt_realise.png`).

## Réalisé

- [x] Extension Odoo de `cours.option` par `_inherit` : cinq Grecques calculées et stockées, bouton « Calculer », vues formulaire (« Paramètres », « Résultats / Grecques ») et liste. Module installé et exécuté dans Odoo 17 pour la première fois ; trois erreurs révélées à l'installation, corrigées.
- [x] Courbe Delta(S) dans la vue graphique d'Odoo (21 points, modèle `cours.option.point`) et Delta du portefeuille (section de Hiba).
- [x] LSTM entraîné sur 10 ans de données réelles d'AAPL, variantes V0 (guide) et V1 (cible sans fuite, section d'Assia), comparé à la persistance, à l'EWMA et au GARCH(1,1) ; exporté pour Odoo (inférence NumPy, sans TensorFlow).
- [x] Bouton « Prédire la volatilité » : le bouton Odoo déclenche l'IA, et le prix avec σ historique et le prix avec σ prédite s'affichent côte à côte.
- [x] Notebooks 01 et 02 sur données réelles (yfinance) ; taux sans risque sourcé, bon du Trésor US à 13 semaines (section de Wilfried : taux continu et séances clôturées).
- [x] Contrôle automatique d'un pricer, utilisable par les groupes 4 à 9 (section de Fatima-ezzahraa).
- [x] Rapport : sections 1 à 5 rédigées et organisation de l'équipe (section de Zineb) ; Gantt réalisé mis à jour.
- [x] Tests : 37 tests pytest et 13 tests Odoo, tous verts.

## Chiffres clés (sorties exécutées)

| Résultat | Valeur |
|---|---|
| Cas du cours dans Odoo (S = K = 100, T = 1, r = 5 %, σ = 20 %) | call 10,4506 ; Delta 0,6368 |
| Call AAPL à la monnaie, 30 jours (S0 = 358,54 ; σ hist. 2 ans 28,97 % ; r = 4,07 %) | 12,2367 |
| Même call dans Odoo, σ historique 1 an (24,97 %) contre σ prédite par le LSTM (20,38 %) | 10,6005 contre 8,7216 |
| LSTM V1 sur le jeu de test (RMSE ; QLIKE) | 0,1159 ; 0,6328 |
| Meilleures références V1 : EWMA (RMSE) ; GARCH(1,1) (QLIKE) | 0,1207 ; 0,5238 |

## Décisions

1. Variante V1 retenue pour Odoo : sa cible n'utilise que des rendements postérieurs à la fenêtre d'entrée ; V0, celle du guide, favorise mécaniquement la persistance.
2. Le prix avec σ prédite est présenté comme une seconde estimation, pas comme un meilleur prix : le LSTM prévoit 5 jours de bourse.
3. Données figées dans `data/*_fallback.csv` : le rapport reste reproductible hors connexion.

## Difficultés et questions

- Les tâches prévues en S3 et S4 (extension Odoo, vues, LSTM) ont été rattrapées en S5 ; le Gantt réalisé le montre.
- Le LSTM n'améliore pas nettement l'EWMA ni le GARCH : nous le présentons tel quel. Le test de significativité suit en S6.
- Question au professeur : le prix avec σ prédite doit-il porter sur la maturité de l'option, ce qui demanderait une prévision à plus long horizon ?

## Prévu pour la S6

- Tests et rédaction : rapport à 80 %, relecture croisée des chiffres du rapport, test de Diebold-Mariano, précision des entrées dans Odoo, Gantt à mi-décembre.
