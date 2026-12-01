# 4. Intégration dans Odoo 17

## 4.1 Architecture

Odoo 17 et PostgreSQL 15 tournent sous Docker (`docker-compose.yml`). L'image Odoo du groupe ajoute seulement NumPy (`Dockerfile.odoo`). Le dossier `src/` est monté dans le conteneur et ajouté au `PYTHONPATH` : Odoo importe `pricing` et `ml` sans recopier le code, si bien que les tests pytest garantissent aussi les calculs faits dans Odoo. Le dossier `models/` est monté en lecture seule : il contient les poids du LSTM.

## 4.2 Extension de `cours.option` (`_inherit`)

Le modèle du TP 0 contient déjà les entrées (`S0`, `K`, `T`, `r`, `sigma`, `type`) et `bs_price` ; on garde ses noms, que reprennent les groupes 4 et 7. L'extension (`models/option_greeks.py`) ajoute les cinq Grecques en champs calculés stockés (`@api.depends` sur les entrées, `store=True` pour trier, grouper et tracer), `sigma_lstm` et `bs_price_lstm`. `cours.portfolio` gagne un Delta total, signé selon la position : c'est le nombre d'actions qui couvre le portefeuille. Un champ calculé ne lève jamais d'exception : une entrée invalide donne 0, et la contrainte du TP 0 refuse `S0 ≤ 0`. Le schéma ci-dessous montre les modèles tels qu'implémentés ; la version prévisionnelle de la S1 (`docs/cadrage/schema_bdd_S1.jpg`) prévoyait un modèle de série de prix séparé, finalement remplacé par `cours.volatility` du TP 0, déjà adapté.

![Schéma de base de données tel qu'implémenté (tools/build_schema.py)](../figures/schema_bdd_final.png){width=95%}

Quatre erreurs n'apparaissent qu'à l'exécution dans Odoo et ont été corrigées lors de la première installation :

- Odoo 17 refuse qu'une vue héritée repère un groupe par son libellé (`//group[@string='Résultats']`) : on vise désormais le groupe qui contient le champ `bs_price`.
- Sur une base neuve, une vue héritée doit être chargée après la vue qu'elle étend : le manifeste chargeait l'extension du formulaire du portefeuille avant ce formulaire. L'erreur, invisible lors d'une simple mise à jour du module, est apparue en l'installant dans une base vide ; l'ordre des fichiers a été corrigé.
- Le paramètre `digits` d'un champ arrondit aussi la valeur enregistrée, pas seulement l'affichage. Imposé à la maturité, il stockait 30 jours sous la forme 0,0822 au lieu de 0,082192 et faussait le prix : la précision d'affichage est réglée dans la vue.
- Pour la même raison, le TP 0 arrondissait `r` et `sigma` à 4 décimales en base (σ = 0,249673 devenait 0,2497 et r = 0,040691 devenait 0,0407) : le prix du call AAPL valait 10,6005 au lieu de 10,5993. L'extension porte ces champs à 6 décimales, et un test Odoo vérifie désormais que le prix enregistré est celui de Python à 10⁻⁶ près.

## 4.3 Vues et boutons

Formulaire avec les groupes « Paramètres du contrat », « Paramètres de marché », « Résultats » et « Résultats / Grecques », et trois boutons : « Calculer », « Courbe Delta(S) », « Prédire la volatilité ». La vue liste affiche le prix et les Grecques. La vue graphique d'Odoo agrège des enregistrements et ne trace pas une fonction : le bouton « Courbe Delta(S) » crée donc 21 points (`cours.option.point`, spot de 50 % à 150 % du strike) que la vue relie.

Le cas de référence du cours, saisi dans Odoo, redonne les valeurs de Python : prix 10,4506, Delta 0,636831, Gamma 0,018762, Vega 37,524, Theta −6,414, Rho 53,232 (première capture ci-dessous). La courbe Delta(S) part de 0 loin hors de la monnaie, vaut 0,6368 à la monnaie et tend vers 1 (seconde capture). Dans un portefeuille de deux calls achetés et d'un put vendu, le Delta total vaut 2 × 0,636831 + 0,363169 = 1,636831.

![Option de référence dans Odoo après « Calculer » (docs/captures/s3_grecques.png)](../captures/s3_grecques.png){width=90%}

![Courbe Delta(S) dans la vue graphique d'Odoo (docs/captures/s4_courbe_delta.png)](../captures/s4_courbe_delta.png){width=90%}

## 4.4 Le bouton déclenche l'IA

L'option est reliée à une série de prix (`cours.volatility`, ici les 253 dernières clôtures d'AAPL). « Prédire la volatilité » calcule la σ historique de la série (→ prix Black-Scholes) et la σ prévue par le LSTM (→ prix avec σ prédite), affichées côte à côte, et enregistre la prévision dans `cours.vol.prediction`. L'inférence se fait en NumPy à partir de `models/lstm_vol.npz` : l'image Odoo n'a pas besoin de TensorFlow, et `src/ml.py` refait exactement le calcul de Keras : 0,203785 dans les deux cas sur la dernière fenêtre (notebook), identité à 10⁻⁵ près sur des poids quelconques (pytest).

Sur le call AAPL à 30 jours (S0 = 358,54, K = 359, r = 4,07 %) : σ historique sur un an = 24,97 % → prix 10,5993 ; σ prédite par le LSTM pour les 5 prochains jours de bourse = 20,38 % → prix 8,7214 (capture ci-dessous). La même prévision est obtenue dans le notebook (0,203785) : Odoo et Python partagent le même code. Une note dans le formulaire rappelle l'écart d'horizon : ce sont deux estimations à comparer, pas un prix « corrigé ».

![Bouton « Prédire la volatilité » : prix avec σ historique et avec σ prédite (docs/captures/s5_prediction.png)](../captures/s5_prediction.png){width=90%}

Autres captures : `docs/captures/s4_liste_options.png` (vue liste), `s4_portefeuille_delta.png` (Delta du portefeuille), `s5_previsions_lstm.png` (historique des prévisions). Elles sont produites par `tools/captures_odoo.py` sur la base de démonstration créée par `tools/demo_odoo.py`.
