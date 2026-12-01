# 7. Organisation, planification et conclusion

## 7.1 Organisation et méthode de travail

**Méthode.** La base du projet (code, tests, notebooks, documents) a été préparée avec l'aide d'un assistant d'intelligence artificielle, comme l'autorise le professeur, puis vérifiée par exécution : tests pytest et Odoo, notebooks sur données réelles, démonstration dans Odoo. Elle a été publiée en trois tranches hebdomadaires (S5, S6, S7). Dans chaque tranche, une section par membre restait à intégrer : un bloc de code ou une partie du rapport, choisi selon son rôle de la semaine, avec un test dédié qui vérifie un résultat connu. Chaque membre a intégré sa section dans sa propre branche, lancé son test puis toute la suite, commité à son nom et ouvert une pull request relue par un autre membre ; il doit savoir expliquer sa partie. Le tableau des tâches (`docs/taches/README.md`) et l'historique Git montrent qui a intégré, testé et défendu chaque partie.

<!-- ▼ SECTION S5-zineb (Cheffe de projet) : organisation de l'équipe -->
<!--
Cinq membres, cinq rôles, rotation à la fin de la S4, visible sur le Gantt :

| Membre | Rôle S1 à S4 | Rôle S5 à S7 (après rotation) |
|---|---|---|
| Wilfried | Chef de projet / finance | Quant / data |
| Assia | Quant / data | Ingénieur IA |
| Fatima-ezzahraa | Développeuse Odoo | Qualité et intégration |
| Hiba | Ingénieure IA | Développeuse Odoo (branche son modèle derrière le bouton) |
| Zineb | Qualité et intégration | Cheffe de projet (rapport) |

Règles suivies chaque semaine : un point d'avancement de 10 minutes au début de la séance, présenté par un membre différent (`docs/avancement/`) ; au moins un commit nominatif par membre, de la forme `[Prénom] verbe + objet` ; une branche par contribution et une pull request relue par un autre membre avant la fusion ; aucun push direct sur `main`. La rotation des rôles a fait passer chacun sur une autre partie du projet : la développeuse Odoo des quatre premières semaines est devenue responsable de la qualité, et l'ingénieure IA est passée au développement Odoo.
-->
<!-- ▲ FIN SECTION S5-zineb -->

## 7.2 Gantt prévu contre réalisé

<!-- ▼ SECTION S6-zineb (Cheffe de projet) : bilan du Gantt à mi-décembre -->
<!--
Le Gantt prévisionnel a été déposé en S1 ; le Gantt réalisé est tenu dans la même source (`docs/gantt/gantt_source.xlsx`, colonnes réelles) et redessiné à chaque séance par `tools/build_gantt_realise.py`.

Bilan au 09/12/2026 (S6) : **18 tâches terminées sur 21**, dont **9 achevées après la semaine prévue**. La fiche de lecture, le schéma, le Gantt prévisionnel et le pricer ont été livrés en S1 ; l'installation de Docker n'a été validée qu'en S2, une semaine après la date prévue. Le retard principal porte sur les tâches prévues en S3 et S4 : l'extension Odoo, les vues, la courbe Delta(S) et l'entraînement du LSTM, rattrapés ensemble en S5. La cause principale : le module Odoo n'avait encore jamais été exécuté, et sa première installation a révélé des erreurs (section 4.2). Le rattrapage a été possible parce que le code financier, testé par pytest dès la S1, n'a pas eu à être repris. Les tâches prévues en S5 et S6 (bouton Odoo vers l'IA, tests, rapport à 80 %) ont été tenues.

![Gantt prévisionnel déposé en S1 (docs/gantt/gantt_previsionnel.png)](../gantt/gantt_previsionnel.png){width=95%}

![Gantt réalisé, état le plus récent (docs/gantt/gantt_realise.png)](../gantt/gantt_realise.png){width=95%}
-->
<!-- ▲ FIN SECTION S6-zineb -->

## 7.3 Limites et perspectives

Le modèle de Black-Scholes suppose une volatilité constante, démentie par le smile de volatilité (Projet 7) ; il ignore les dividendes et ne traite que les options européennes (les options américaines relèvent du Projet 4). La prévision de volatilité porte sur 5 jours alors que les options durent souvent plus longtemps, et elle n'a été évaluée que sur une période de test. Perspectives : prévoir la volatilité moyenne jusqu'à l'échéance, valider les modèles sur plusieurs périodes successives, utiliser des données intrajournalières pour mieux mesurer la volatilité réalisée, et calibrer le modèle sur les prix d'options observés (volatilité implicite) quand des données historiques seront disponibles.

## 7.4 Conclusion

<!-- ▼ SECTION S7-zineb (Cheffe de projet) : conclusion -->
<!--
Le projet livre un pricer de Black-Scholes prouvé juste par trois vérifications indépendantes : il redonne le cas du cours (call 10,4506, Delta 0,6368), ses Grecques coïncident avec les dérivées numériques, et la parité call-put tient à 10⁻¹⁴ près. Ce pricer est intégré à Odoo 17 par héritage du module du TP 0 : Grecques calculées et stockées, courbe Delta(S), Delta du portefeuille, et un bouton qui appelle le LSTM et affiche côte à côte le prix avec la volatilité historique et le prix avec la volatilité prédite. Sur dix ans de données réelles d'AAPL, le LSTM obtient la plus faible erreur quadratique (RMSE 0,1159 sur le test), mais sans écart significatif avec l'EWMA et le GARCH, qui restent meilleurs selon la QLIKE : nous retenons qu'un réseau de neurones n'apporte pas ici de gain démontrable sur les modèles classiques de volatilité, et nous l'avons écrit tel quel.

Bilan final du Gantt : **21 tâches terminées sur 21**, dont **10 achevées après la semaine prévue**, toutes rattrapées avant la remise. Les groupes 4, 5, 6, 7 et 9 peuvent réutiliser `bs_price` et `greeks` avec les conventions de `docs/cadrage/CONVENTIONS.md`, les valeurs de référence de l'annexe A et le contrôle automatique `tools/qualite.py`. Ce que nous retenons : tester sur une grille de paramètres plutôt que sur un seul exemple, exécuter le code dans Odoo le plus tôt possible, et comparer tout modèle d'IA à des références simples avant de conclure.
-->
<!-- ▲ FIN SECTION S7-zineb -->
