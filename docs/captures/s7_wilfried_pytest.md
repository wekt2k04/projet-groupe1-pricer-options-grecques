# Preuve d'exécution du test S7 — Wilfried

- Révision testée : `8a7fe6ae285aa25e31a1bb844ac522ad65ef6c48` (`origin/main` avant cette PR).
- Date d'exécution : 2026-12-23 14:54:35 +00:00.
- Environnement : Windows, Python 3.13.5, pytest 8.3.4.
- Code de sortie des deux commandes : `0`.

## Test dédié à la section S7

`python -m pytest -q tests/test_valeurs_reference.py::test_table_reference`

```text
.                                                                        [100%]
1 passed in 0.55s
```

## Suite pytest du dépôt

`python -m pytest -q`

```text
...............s.s..........................s.                           [100%]
43 passed, 3 skipped in 3.19s
```

Le test dédié vérifie les valeurs de référence, la parité call-put et la présence du tableau généré dans `docs/rapport/08_annexe_valeurs_reference.md`.
