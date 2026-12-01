# Tâches hebdomadaires

**Principe.** La base du projet a été préparée avec l'aide d'un assistant d'IA, comme l'autorise le professeur, et vérifiée par exécution (tests, notebooks sur données réelles, Odoo). Elle est publiée en trois tranches cumulatives : `prep/s5`, `prep/s6`, `prep/s7`. Dans chaque tranche, une section par membre reste commentée, choisie selon son rôle de la semaine ; chacun l'intègre, la teste, la commite à son nom et l'explique. Le reste de la tranche est complet.

**Chaque semaine.**

1. Wilfried, qui détient les branches, publie `prep/sX` et la fusionne lui-même dans `main`, tests verts (ceux des sections encore commentées sont ignorés, avec leur raison), puis prévient le groupe. Dates fixes : `prep/s5` le 01/12, `prep/s6` le 02/12 et `prep/s7` le 09/12, après la séance. Une section non intégrée avant la séance arrive décommentée avec la tranche suivante : son membre n'a plus de commit à faire pour cette semaine.
2. Chaque membre fait `git pull`, crée sa branche, décommente sa section et lance son test, qui passe.
3. Il commite à son nom, pousse et ouvre sa pull request.
4. Un autre membre la relit et la fusionne.

Le rapporteur de la semaine télécharge le point d'avancement déjà prêt (`docs/avancement/`) la veille de la séance, le poste dans le groupe, le dépose sur le Drive du professeur et le présente. Règles : jamais de commit au nom d'un autre membre ; une PR par personne et par semaine ; modifications limitées à sa section.

| Semaine | Membre (rôle) | Section | Test dédié | Rapporteur |
|---|---|---|---|---|
| S5 (02/12/2026) | Wilfried (Quant / data) | [Taux sans risque continu et séances clôturées](wilfried_s5.md) — `src/data.py` | `tests/test_data.py::test_taux_continu_et_seances_cloturees` |  |
| S5 (02/12/2026) | Assia (Ingénieure IA) | [Jeu de données V1 : cible strictement future](assia_s5.md) — `src/ml.py` | `tests/test_ml.py::test_v1_cible_strictement_future` |  |
| S5 (02/12/2026) | Fatima-ezzahraa (Qualité et intégration) | [Contrôle automatique d'un pricer](fatima-ezzahraa_s5.md) — `tools/qualite.py` | `tests/test_qualite.py::test_verifier_pricer` | **rapporteur** |
| S5 (02/12/2026) | Hiba (Développeuse Odoo) | [Delta du portefeuille dans Odoo](hiba_s5.md) — `odoo_addons/cours_derives/models/option_greeks.py` | `odoo_addons/cours_derives/tests/test_option_greeks.py (test_delta_du_portefeuille)` |  |
| S5 (02/12/2026) | Zineb (Cheffe de projet) | [Rapport, section 7.1 : organisation de l'équipe](zineb_s5.md) — `docs/rapport/07_gestion_projet.md` | `tests/test_rapport_organisation.py::test_organisation` |  |
