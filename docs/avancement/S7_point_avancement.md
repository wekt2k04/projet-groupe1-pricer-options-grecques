# Point d'avancement S7 — Groupe 1 · Pricer d'options et Grecques

Séance du 16/12/2026. Présentation : 10 minutes, par Zineb (cheffe de projet). Pièces jointes : rapport final (`docs/rapport/rapport_final.pdf`), Gantt réalisé (`docs/avancement/S7_gantt_realise.png`), archive de remise (`docs/remise/projet-groupe1-final.zip`).

## Réalisé

- [x] Rapport final complet avec le Gantt prévu et réalisé, les limites et la conclusion (section de Zineb).
- [x] Annexe A : valeurs de référence du pricer pour les groupes 4, 5, 6, 7 et 9 (section de Wilfried).
- [x] Prévision du jour hors Odoo, pour la démonstration et le plan B (section d'Assia).
- [x] Base de démonstration Odoo : options de référence, call AAPL relié à un an de cours, portefeuille (section de Hiba) ; captures de chaque étape.
- [x] Archive de remise construite et contrôlée : fichiers exigés présents, aucun fichier à exclure (section de Fatima-ezzahraa).
- [x] Plan de soutenance : déroulé de 15 minutes, script de démonstration, plan B, questions.
- [x] Tests : 46 tests pytest et 14 tests Odoo, tous verts.

## Chiffres clés (sorties exécutées)

| Résultat | Valeur |
|---|---|
| Gantt final | 21 tâches terminées sur 21, dont 10 achevées après la semaine prévue |
| Prévision du jour (dernière clôture le 27/11/2026, S0 = 358,54) | σ historique 1 an 24,97 % ; σ prédite par le LSTM 20,38 % |
| Call AAPL à la monnaie à 30 jours dans Odoo : σ historique ; σ prédite | 10,5993 ; 8,7214 |
| Cas de référence de l'annexe A | call 10,4506 ; put 5,5735 ; Delta 0,6368 et −0,3632 |

## Décisions

1. Démonstration sur la base préparée (`tools/demo_odoo.py`) ; plan B : captures et prévision du jour hors Odoo.
2. Répartition de la soutenance : introduction et conclusion par Zineb, théorie et Python par Wilfried, démonstration Odoo par Hiba, IA par Assia, tests et qualité par Fatima-ezzahraa.

## Difficultés et questions

- L'archive de remise doit être régénérée après la fusion des dernières pull requests (`python tools/build_archive.py`, puis `python tools/verifier_archive.py`).
- Question au professeur : l'archive doit-elle contenir les notebooks avec leurs sorties (choix actuel) ?

## Prévu pour la remise (22-23/12/2026)

- Répétition chronométrée de la soutenance, deux fois, la dernière sur l'ordinateur de la démonstration ; remise du rapport final et de l'archive.
