# 3. Données et implémentation Python

## 3.1 Données

Source : cours de clôture ajustés d'AAPL téléchargés par `yfinance`, 2 ans pour le pricer (notebook `01_donnees`) et 10 ans pour l'IA (notebook `03_ia`). Seules les séances clôturées sont gardées : un cours relevé pendant la séance n'est pas une clôture. Chaque notebook enregistre les données qu'il a utilisées dans `data/*_fallback.csv`, versionné ; sans réseau, le même calcul relit ce fichier et affiche `SOURCE = csv`. Rendements `r_t = ln(S_t/S_{t−1})` ; volatilité historique annualisée `σ = écart-type(r_t) × √252`.

Résultats du notebook `01_donnees` (source `yfinance`, séances du 02/12/2024 au 27/11/2026) : 499 cours de clôture, soit 498 rendements, aucune valeur manquante ; dernier cours S0 = 358,54 $ ; **σ historique = 28,97 %**. La volatilité réalisée sur 5 jours (seconde figure ci-dessous) montre le regroupement de la volatilité, avec un pic en avril 2025 : c'est ce phénomène que le LSTM cherche à prévoir.

Taux sans risque : AAPL étant coté en dollars, on prend le rendement du bon du Trésor américain à 13 semaines (`^IRX`, Yahoo Finance) à la même date que le dernier cours : 4,153 % le 27/11/2026, converti en taux continu `r = ln(1 + 4,153 %) = 4,07 %`, conformément à `docs/cadrage/CONVENTIONS.md`.

![Cours de clôture ajusté d'AAPL, 2 ans](../figures/fig_01_prix.png){width=85%}

![Volatilité réalisée sur 5 jours (annualisée) et volatilité historique sur 2 ans](../figures/fig_02_vol_realisee_5j.png){width=85%}

## 3.2 Le module `src/pricing.py`

`bs_price(S, K, T, r, sigma, kind)` et `greeks(...)`, qui renvoie `{delta, gamma, vega, theta, rho}`, acceptent des scalaires ou des tableaux NumPy (une courbe entière se calcule en un appel). La loi normale utilise SciPy si présent, sinon `math.erf`, ce qui permet l'import dans l'image Odoo. Les cas limites (`T = 0`, `σ = 0`) renvoient la valeur intrinsèque actualisée et des Grecques déterministes au lieu d'une division par zéro ; les entrées invalides (`S ≤ 0`, `K ≤ 0`, `T < 0`, `σ < 0`) lèvent `ValueError`. Options `theta_per_day` (Theta par jour) et `vega_per_pct` (Vega pour 1 point de volatilité).

## 3.3 Trois preuves que le calcul est juste

| Vérification | Méthode | Résultat |
|---|---|---|
| Valeur de référence | comparaison au cours (S = K = 100, T = 1, r = 5 %, σ = 20 %) | call 10,4506, put 5,5735, Delta 0,6368 |
| Différences finies | `(V(x+h) − V(x−h))/2h` pour chaque Grecque (différence seconde pour Gamma) | écart relatif maximal 8,3 × 10⁻⁷ (Gamma), autour de 10⁻¹⁰ pour les autres |
| Équation de Black-Scholes | `Θ + ½σ²S²Γ + rSΔ − rV = 0` | vérifiée sur une grille (pytest) |
| Parité call-put | `C − P − (S − K·e^(−rT))` | 2,1 × 10⁻¹⁴ au plus sur 72 combinaisons (notebook), 243 combinaisons dans pytest |

![Delta et Gamma en fonction du spot (K = 100) : le Gamma est maximal à la monnaie](../figures/fig_03_delta_gamma.png){width=85%}

## 3.4 Cas AAPL

Call et put à la monnaie (S0 = 358,54 $, clôture du 27/11/2026, K = 359), échéance 30 jours (T = 30/365), σ historique = 28,97 %, r = 4,07 % (notebook `02_modele_python`, `docs/figures/resultats_aapl.csv`) :

| Option | Prix | Delta | Gamma | Vega | Theta (par an) | Rho |
|---|---|---|---|---|---|---|
| Call | 12,2367 | 0,5265 | 0,0134 | 40,92 | −79,29 | 14,51 |
| Put | 11,4981 | −0,4735 | 0,0134 | 40,92 | −64,73 | −14,90 |

Lecture : le Delta du call, à peine supérieur à 0,5, est celui d'une option presque à la monnaie ; Gamma et Vega sont identiques pour le call et le put, comme le veut la théorie ; le Theta de −79,29 par an représente une perte de valeur d'environ 0,22 $ par jour calendaire, forte parce que l'échéance est proche. La parité est vérifiée à 10⁻¹⁴ près sur ce cas.

![Prix du call selon σ et selon T](../figures/fig_04_sensibilites.png){width=85%}
