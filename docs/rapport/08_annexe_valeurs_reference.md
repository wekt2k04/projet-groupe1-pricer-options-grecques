# Annexe A. Valeurs de référence pour les groupes qui réutilisent le pricer

Les groupes 4, 5, 6, 7 et 9 appellent `bs_price` et `greeks`. Pour vérifier une intégration, comparer ses sorties à ce tableau, produit par `tools/valeurs_reference.py` à partir de `src/pricing.py`. Unités : `T` en années, `r` taux continu, `σ` annualisée ; Theta par an, Vega pour 1,00 de σ, Rho pour 1,00 de r (`docs/cadrage/CONVENTIONS.md`). La première ligne est le cas de référence du cours. Un contrôle automatique est disponible : `python tools/qualite.py`.

| S | K | T | r | σ | Type | Prix | Delta | Gamma | Vega | Theta | Rho |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 | 100 | 1,00 | 0,05 | 0,20 | call | 10,4506 | 0,6368 | 0,0188 | 37,524 | −6,414 | 53,232 |
| 100 | 100 | 1,00 | 0,05 | 0,20 | put | 5,5735 | −0,3632 | 0,0188 | 37,524 | −1,658 | −41,890 |
| 100 | 110 | 0,50 | 0,03 | 0,25 | call | 3,8986 | 0,3572 | 0,0211 | 26,383 | −7,550 | 15,911 |
| 100 | 110 | 0,50 | 0,03 | 0,25 | put | 12,2609 | −0,6428 | 0,0211 | 26,383 | −4,300 | −38,270 |
| 120 | 100 | 2,00 | 0,00 | 0,30 | call | 30,1294 | 0,7395 | 0,0064 | 55,099 | −4,132 | 117,226 |
| 120 | 100 | 2,00 | 0,00 | 0,30 | put | 10,1294 | −0,2605 | 0,0064 | 55,099 | −4,132 | −82,774 |
| 90 | 100 | 0,25 | 0,04 | 0,35 | call | 3,0382 | 0,3237 | 0,0228 | 16,169 | −12,362 | 6,523 |
| 90 | 100 | 0,25 | 0,04 | 0,35 | put | 12,0432 | −0,6763 | 0,0228 | 16,169 | −8,402 | −18,228 |
