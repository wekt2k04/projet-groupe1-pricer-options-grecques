# Point d'avancement S6 — Groupe 1 · Pricer d'options et Grecques

Séance du 09/12/2026. Présentation : 10 minutes, par Wilfried (quant / data). Pièces jointes : rapport à l'état de la semaine (`docs/avancement/S6_rapport.pdf`, environ 80 %), Gantt réalisé (`docs/avancement/S6_gantt_realise.png`).

## Réalisé

- [x] Module Odoo finalisé : `r` et `sigma` ne sont plus arrondis à 4 décimales à l'enregistrement (section de Hiba). Un test Odoo dédié vérifie que le prix enregistré est celui de Python à 10⁻⁶ près ; il échoue sans le correctif.
- [x] Test de Diebold-Mariano : les écarts entre le LSTM et les références sont-ils significatifs ? (section d'Assia).
- [x] Grecques par différences finies, en fonction réutilisable par les autres groupes (section de Wilfried).
- [x] Relecture croisée automatique des chiffres du rapport contre les sorties des notebooks : aucun écart (section de Fatima-ezzahraa).
- [x] Bilan du Gantt à mi-décembre dans le rapport (section de Zineb).
- [x] Erreurs volontaires dans les formules (Vega, Theta) : toutes détectées par les tests.
- [x] Rapport à environ 80 % : sections 1 à 6, organisation et Gantt.
- [x] Tests : 41 tests pytest et 14 tests Odoo, tous verts.

## Chiffres clés (sorties exécutées)

| Résultat | Valeur |
|---|---|
| Call AAPL à 30 jours dans Odoo, σ historique, avant et après le correctif de précision | 10,6005 → 10,5993 |
| Même call avec la σ prédite par le LSTM (20,38 %), après le correctif | 8,7214 |
| Diebold-Mariano, LSTM contre persistance (statistique ; p-valeur) | −2,947 ; 0,003 |
| Diebold-Mariano, LSTM contre EWMA ; contre GARCH(1,1) (p-valeurs) | 0,519 ; 0,311 |
| Gantt au 09/12 | 18 tâches terminées sur 21, dont 9 après la semaine prévue |

## Décisions

1. Conclusion IA : le LSTM bat nettement la persistance, mais ne fait pas mieux que l'EWMA et le GARCH de façon significative ; le GARCH reste meilleur selon la QLIKE. Nous le présenterons ainsi.
2. Gel fonctionnel du module Odoo : seules des corrections sont acceptées jusqu'à la remise.

## Difficultés et questions

- L'arrondi silencieux des entrées hérité du TP 0 n'était visible ni à l'écran ni dans les tests du TP : un test dédié l'a révélé.
- Question au professeur : format attendu pour la démonstration en direct (base préparée ou saisie devant le jury) ?

## Prévu pour la S7

- Rapport final assemblé avec le Gantt réalisé, archive de remise vérifiée, annexe des valeurs de référence pour les groupes 4 à 9, base de démonstration, prévision du jour, conclusion ; répétition de la soutenance.
