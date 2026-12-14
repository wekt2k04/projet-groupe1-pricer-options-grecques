# Tâches hebdomadaires

**Principe.** La base du projet a été préparée avec l'aide d'un assistant d'IA, comme l'autorise le professeur, et vérifiée par exécution (tests, notebooks sur données réelles, Odoo). Elle est publiée en trois tranches cumulatives : `prep/s5`, `prep/s6`, `prep/s7`. Dans chaque tranche, une section par membre reste commentée, choisie selon son rôle de la semaine ; chacun l'intègre, la teste, la commite à son nom et l'explique. Le reste de la tranche est complet.

**Chaque semaine.**

1. Wilfried, qui détient les branches, publie `prep/sX` et la fusionne lui-même dans `main`, tests verts (ceux des sections encore commentées sont ignorés, avec leur raison), puis prévient le groupe. Dates fixes : `prep/s5` le 01/12, `prep/s6` le 02/12 et `prep/s7` le 09/12, après la séance. Une section non intégrée reste commentée, et son test ignoré, tant que son membre ne l'a pas intégrée : personne ne le fait à sa place.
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
| S6 (09/12/2026) | Wilfried (Quant / data) | [Grecques par différences finies](wilfried_s6.md) — `src/pricing.py` | `tests/test_pricing.py::test_grecques_numeriques_identiques_aux_analytiques` | **rapporteur** |
| S6 (09/12/2026) | Assia (Ingénieure IA) | [Test de Diebold-Mariano](assia_s6.md) — `src/ml.py` | `tests/test_ml.py::test_diebold_mariano` |  |
| S6 (09/12/2026) | Fatima-ezzahraa (Qualité et intégration) | [Relecture croisée des chiffres du rapport](fatima-ezzahraa_s6.md) — `tools/verifier_rapport.py` | `tests/test_verifier_rapport.py::test_verifier_chiffres_rapport` |  |
| S6 (09/12/2026) | Hiba (Développeuse Odoo) | [Précision des entrées dans Odoo](hiba_s6.md) — `odoo_addons/cours_derives/models/option_greeks.py` | `odoo_addons/cours_derives/tests/test_option_greeks.py (test_entrees_non_arrondies)` |  |
| S6 (09/12/2026) | Zineb (Cheffe de projet) | [Rapport, section 7.2 : Gantt prévu contre réalisé](zineb_s6.md) — `docs/rapport/07_gestion_projet.md` | `tests/test_rapport_gantt.py::test_bilan_gantt_mi_parcours` |  |
| S7 (16/12/2026) | Wilfried (Quant / data) | [Annexe A : valeurs de référence pour les autres groupes](wilfried_s7.md) — `tools/valeurs_reference.py` | `tests/test_valeurs_reference.py::test_table_reference` |  |
| S7 (16/12/2026) | Assia (Ingénieure IA) | [Prévision du jour pour la démonstration](assia_s7.md) — `tools/prevision_du_jour.py` | `tests/test_prevision_du_jour.py::test_prevoir` |  |
| S7 (16/12/2026) | Fatima-ezzahraa (Qualité et intégration) | [Contrôle de l'archive de remise](fatima-ezzahraa_s7.md) — `tools/verifier_archive.py` | `tests/test_verifier_archive.py::test_verifier_archive` |  |
| S7 (16/12/2026) | Hiba (Développeuse Odoo) | [Base de démonstration Odoo](hiba_s7.md) — `tools/demo_odoo.py` | `tests/test_demo_odoo.py::test_script_demo` |  |
| S7 (16/12/2026) | Zineb (Cheffe de projet) | [Rapport, section 7.4 : conclusion](zineb_s7.md) — `docs/rapport/07_gestion_projet.md` | `tests/test_rapport_conclusion.py::test_conclusion` | **rapporteur** |
