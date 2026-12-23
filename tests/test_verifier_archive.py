
import zipfile

from sections import RACINE, exiger_section


def creer_archive(chemin, fichiers):
    with zipfile.ZipFile(chemin, "w") as archive:
        for fichier in fichiers:
            archive.writestr(f"projet-groupe1/{fichier}", "x")


def test_verifier_archive(tmp_path):

    exiger_section(
        "tools/verifier_archive.py",
        "S7-fatima",
        "docs/taches/fatima-ezzahraa_s7.md"
    )

    from verifier_archive import OBLIGATOIRES, verifier_archive

    # Vérification d'une archive conforme
    archive_valide = tmp_path / "bonne.zip"
    creer_archive(archive_valide, OBLIGATOIRES)

    assert verifier_archive(archive_valide) == []

    # Vérification d'une archive contenant des erreurs
    archive_invalide = tmp_path / "mauvaise.zip"

    fichiers_incomplets = OBLIGATOIRES[1:]

    with zipfile.ZipFile(archive_invalide, "w") as archive:
        for fichier in fichiers_incomplets:
            archive.writestr(f"projet-groupe1/{fichier}", "x")

        archive.writestr(
            "projet-groupe1/src/__pycache__/pricing.cpython-312.pyc",
            "x"
        )

    resultat = verifier_archive(archive_invalide)

    assert sorted(resultat) == [
        "manquant : README.md",
        "à exclure : src/__pycache__/pricing.cpython-312.pyc"
    ]

    # Vérification de l'archive finale du dépôt
    archive_remise = RACINE / "docs/remise/projet-groupe1-final.zip"

    if archive_remise.exists():
        assert verifier_archive(archive_remise) == []
