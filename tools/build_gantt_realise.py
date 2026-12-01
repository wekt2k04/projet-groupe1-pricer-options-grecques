"""Gantt réalisé (livrable final obligatoire) à partir de docs/gantt/gantt_source.xlsx.

Prévu en gris clair, réalisé en couleur (vert : terminé, orange : en cours jusqu'à la semaine atteinte). Les colonnes
sont repérées par leur titre, ligne 4 de la feuille « Gantt » ; la semaine atteinte est la plus grande semaine réelle
renseignée. Usage : python tools/build_gantt_realise.py [sortie.png]   (défaut : docs/gantt/gantt_realise.png)
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from openpyxl import load_workbook  # noqa: E402

RACINE = Path(__file__).resolve().parents[1]
SEANCES = {1: "11/11/2026", 5: "02/12/2026", 6: "09/12/2026", 7: "16/12/2026"}


def lire_taches(chemin=RACINE / "docs/gantt/gantt_source.xlsx"):
    ws = load_workbook(chemin)["Gantt"]
    entetes = {str(c.value).strip(): c.column - 1 for c in ws[4] if c.value}
    noms = ("Tâche", "Responsable", "Début prévu (S)", "Fin prévue (S)", "Début réel (S)", "Fin réelle (S)", "Statut")
    taches = []
    for ligne in ws.iter_rows(min_row=5, values_only=True):
        if not ligne[entetes["Tâche"]]:
            break
        taches.append(tuple(ligne[entetes[n]] for n in noms))
    return taches


def dessiner(taches, sortie):
    nombre = lambda x: isinstance(x, (int, float))  # noqa: E731
    semaine = max([t[5] for t in taches if nombre(t[5])] + [t[4] for t in taches if nombre(t[4])])
    fig, ax = plt.subplots(figsize=(14, 0.42 * len(taches) + 2), dpi=150)
    for i, (nom, resp, dp, fp, dr, fr, statut) in enumerate(taches):
        y = len(taches) - 1 - i
        ax.barh(y + 0.18, fp - dp + 1, left=dp - 1, height=0.32, color="#D9D9D9")
        if nombre(dr):
            termine = statut == "Terminé" and nombre(fr)
            fin = fr if termine else semaine
            ax.barh(y - 0.18, fin - dr + 1, left=dr - 1, height=0.32, color="#009E73" if termine else "#E69F00")
        ax.text(max(fp, fr if nombre(fr) else 0, semaine if nombre(dr) and statut != "Terminé" else 0) + 0.08, y,
                resp or "", va="center", fontsize=7.5, color="#555555")
    ax.axvline(semaine, color="#CC3311", lw=1.2, ls="--")
    ax.text(semaine, len(taches) - 0.2, f" fin S{semaine}", color="#CC3311", fontsize=8, va="bottom")
    ax.set_yticks(range(len(taches)))
    ax.set_yticklabels([t[0] for t in taches][::-1], fontsize=8.5)
    ax.set_xticks([w + 0.5 for w in range(7)])
    ax.set_xticklabels([f"S{w + 1}" for w in range(7)])
    ax.set_xlim(0, 8.3)
    for w in range(8):
        ax.axvline(w, color="#EEEEEE", lw=0.8, zorder=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    date = f", séance du {SEANCES[semaine]}" if semaine in SEANCES else ""
    ax.set_title(f"Gantt réalisé — Groupe 1 · Pricer d'Options & Grecques — état à la S{semaine}{date}",
                 loc="left", fontsize=12, fontweight="bold")
    ax.legend(handles=[Patch(color="#D9D9D9", label="prévu"), Patch(color="#009E73", label="réalisé, terminé"),
                       Patch(color="#E69F00", label="réalisé, en cours")], loc="upper center", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(sortie)
    plt.close(fig)
    return semaine


if __name__ == "__main__":
    sortie = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "docs/gantt/gantt_realise.png"
    s = dessiner(lire_taches(), sortie)
    print(f"{sortie} : état à la S{s}")
