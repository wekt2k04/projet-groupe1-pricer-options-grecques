# Groupe 1 — Projet 1 : Pricer d'Options & Grecques

Module *Finance des Marchés et ERP* — ENSA Safi, cycle ingénieur Informatique Décisionnelle et IA, 2026-2027 (Pr Abdelilah Jraifi).

L'outil valorise une option européenne par le modèle de Black-Scholes, calcule ses cinq Grecques, les expose dans Odoo 17 en étendant `cours.option` (module `cours_derives` du TP 0), et prévoit la volatilité par un réseau LSTM dont la prévision est appelée depuis un bouton Odoo. C'est le projet « socle » : les groupes 4, 5, 6, 7 et 9 réutilisent `bs_price` et `greeks`.

**Rapport final : [`docs/rapport/rapport_final.pdf`](docs/rapport/rapport_final.pdf).** Pour comprendre le projet : [`docs/comprendre/COMPRENDRE.md`](docs/comprendre/COMPRENDRE.md) ; la matière dans son ensemble : [`docs/comprendre/MATIERE.md`](docs/comprendre/MATIERE.md) ; unités communes : [`docs/cadrage/CONVENTIONS.md`](docs/cadrage/CONVENTIONS.md).

## Résultats

| Résultat | Valeur |
|---|---|
| Cas du cours (S = K = 100, T = 1, r = 5 %, σ = 20 %) | call 10,4506 ; put 5,5735 ; Delta 0,6368 ; Gamma 0,0188 ; Vega 37,524 ; Theta −6,414 ; Rho 53,232 |
| Preuves du pricer | différences finies (écart relatif ≤ 8,3 × 10⁻⁷), équation de Black-Scholes, parité call-put à 10⁻¹⁴ |
| Données | AAPL, cours de clôture ajustés (yfinance) : 2 ans pour le pricer (σ historique 28,97 %), 10 ans pour l'IA |
| Call AAPL à la monnaie à 30 jours (S0 = 358,54, r = 4,07 % sourcé sur ^IRX) | 12,2367 |
| LSTM, volatilité des 5 jours suivants, jeu de test | RMSE 0,1159 ; meilleur que la persistance (p = 0,003), sans écart significatif avec l'EWMA et le GARCH(1,1) |
| Odoo | Grecques stockées, courbe Delta(S), Delta du portefeuille, bouton « Prédire la volatilité » (prix avec σ historique et avec σ prédite) |
| Tests | 46 tests pytest et 14 tests Odoo, tous verts |

## Démarrage rapide

```bash
python -m venv .venv && source .venv/bin/activate      # Windows : .venv\Scripts\activate ; Python 3.10 à 3.12
pip install -r requirements.txt
pytest                                                  # 46 tests
docker compose up -d --build                            # Odoo 17 (+ NumPy) sur http://localhost:8069
docker compose run --rm web odoo -d groupe1 -i cours_derives --stop-after-init                    # installe le module
docker compose run --rm web odoo -d groupe1 -u cours_derives --test-tags /cours_derives --stop-after-init   # 14 tests Odoo
```

```python
from pricing import bs_price, greeks      # depuis src/ (pytest.ini règle le chemin)
bs_price(100, 100, 1, 0.05, 0.20, "call")   # 10.4506
greeks(100, 100, 1, 0.05, 0.20, "call")     # delta 0.6368, gamma 0.0188, vega 37.52, theta -6.41, rho 53.23
```

Notebooks : `jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb` (yfinance, sinon les CSV figés de `data/`). Démonstration Odoo : `tools/demo_odoo.py` (base de démonstration) et `tools/captures_odoo.py` (captures). Prévision du jour hors Odoo : `python tools/prevision_du_jour.py`.

## Arborescence

| Dossier / fichier | Contenu |
|---|---|
| `src/` | `pricing.py` (Black-Scholes, Grecques, parité, Grecques numériques), `data.py` (données, volatilité, taux sans risque), `ml.py` (jeux de données, références, métriques, Diebold-Mariano, inférence LSTM en NumPy) |
| `tests/` | tests pytest du code, des outils et de la cohérence du rapport |
| `notebooks/` | `01_donnees`, `02_modele_python`, `03_ia`, exécutés sur données réelles |
| `odoo_addons/cours_derives/` | module du TP 0 étendu par `_inherit` : modèles, vues, droits, tests Odoo |
| `data/`, `models/` | données figées (`*_fallback.csv`) et poids du LSTM (`lstm_vol.npz`, lus par Odoo) |
| `tools/` | génération des documents (rapport, Gantt, schéma, annexe, archive), contrôles qualité, démonstration Odoo |
| `docs/` | rapport, points d'avancement, Gantt, figures, captures, cadrage, explications, équipe, tâches (voir [`docs/README.md`](docs/README.md)) |
| `docker-compose.yml`, `Dockerfile.odoo` | Odoo 17 (+ NumPy, pour importer `src/`) et PostgreSQL 15 |
| `CLAUDE.md` | fichier de pilotage du projet (état, décisions, journal) |

## Équipe et rôles

| Membre (filière) | GitHub | Rôle S1 à S4 | Rôle S5 à S7 (après rotation) |
|---|---|---|---|
| TSETSE Komla Edem Wilfried (IDIA3) | `wekt2k04` | Chef de projet / finance | Quant / data |
| SADOUR Assia (IDIA3) | `as7ia` | Quant / data | Ingénieur IA |
| EL ANKOUD Fatima-ezzahraa (GINF3) | `fatimaezzahraaelankoud` | Développeuse Odoo | Qualité et intégration |
| BOULHAIL Hiba (IDIA3) | `Hiba-2004` | Ingénieure IA | Développeuse Odoo (branche son modèle derrière le bouton) |
| ELAMRANI Zineb (GINF3) | `elamrani-zineb` | Qualité et intégration | Cheffe de projet (rapport) |

Méthode de travail : la base a été préparée avec l'aide d'un assistant d'IA, comme l'autorise le professeur ; chaque membre a intégré, testé et expliqué sa partie, commitée à son nom et relue par un autre membre (rapport, section 7.1 ; tâches : [`docs/taches/README.md`](docs/taches/README.md)). Discipline Git : `[Prénom] verbe + objet`, une branche et une pull request relue par contribution, aucun push direct sur `main`.
