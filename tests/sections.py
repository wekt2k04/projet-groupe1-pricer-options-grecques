"""Sections à décommenter (travail hebdomadaire de chaque membre, docs/taches/).

Une section est un bloc délimité par deux lignes repères :
    ▼ SECTION <id> ...        (début)
    ▲ FIN SECTION <id>         (fin)
Elle est « active » quand son contenu n'est plus commenté : lignes Python sans « # » en tête, ou texte Markdown
qui n'est plus entouré par les lignes « <!-- » et « --> ». Le test dédié d'une section est ignoré (avec la raison)
tant qu'elle est commentée, et vérifie un résultat connu dès qu'elle est décommentée.
"""
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]


def _corps(chemin, ident):
    lignes = (RACINE / chemin).read_text(encoding="utf-8").splitlines()
    debut = [i for i, l in enumerate(lignes) if f"▼ SECTION {ident} " in l + " "]
    fin = [i for i, l in enumerate(lignes) if f"▲ FIN SECTION {ident}" in l]
    if len(debut) != 1 or len(fin) != 1 or fin[0] <= debut[0]:
        raise AssertionError(f"Repères de la section {ident} introuvables ou en double dans {chemin}")
    return lignes[debut[0] + 1:fin[0]]


def section_active(chemin, ident):
    """True si la section `ident` du fichier `chemin` (relatif à la racine du dépôt) est décommentée."""
    corps = [l.strip() for l in _corps(chemin, ident) if l.strip()]
    if str(chemin).endswith(".md"):
        return not (corps and corps[0] == "<!--")
    return any(not l.startswith("#") for l in corps)


def contenu_section(chemin, ident):
    """Texte de la section (lignes entre les deux repères)."""
    return "\n".join(_corps(chemin, ident))


def exiger_section(chemin, ident, fiche):
    """Ignore le test appelant (pytest.skip) tant que la section n'est pas décommentée."""
    if not section_active(chemin, ident):
        pytest.skip(f"section {ident} encore commentée ({chemin}) : voir {fiche}")
