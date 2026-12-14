"""Base de démonstration Odoo (soutenance et plan B) : écrit sur la sortie standard un script pour `odoo shell`.

Usage, à la racine du dépôt (après les notebooks 01 et 03) :
    docker compose run --rm web odoo -d g1_demo -i cours_derives --without-demo=all --stop-after-init
    python tools/demo_odoo.py | docker compose run --rm -T web odoo shell -d g1_demo --no-http

Crée : la série de prix AAPL (un an de clôtures réelles, data/aapl_2y_fallback.csv), le call et le put de
référence du cours (S = K = 100, T = 1, r = 5 %, σ = 20 %), un call AAPL à la monnaie à 30 jours relié à la
série, et un portefeuille (2 calls achetés, 1 put vendu) ; puis clique sur « Calculer ». « Prédire la volatilité »
reste à cliquer pendant la démonstration (tools/captures_odoo.py le fait). Relancer remplace tout.
"""
import csv
import json
import math
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


# ▼ SECTION S7-hiba (Développeuse Odoo) : script de la base de démonstration
# def script_demo(racine=RACINE):
#     """Texte du script `odoo shell` qui crée les enregistrements de démonstration à partir des données du dépôt."""
#     with open(Path(racine) / "data/aapl_2y_fallback.csv", encoding="utf-8") as f:
#         lignes = list(csv.DictReader(f))
#     prix = [round(float(l["Close"]), 4) for l in lignes[-253:]]          # 252 rendements, environ un an de bourse
#     debut, fin = lignes[-253]["Date"][:10], lignes[-1]["Date"][:10]
#     p = json.loads((Path(racine) / "docs/figures/parametres_aapl.json").read_text(encoding="utf-8"))
#     rendements = [math.log(b / a) for a, b in zip(prix, prix[1:])]
#     m = sum(rendements) / len(rendements)
#     sigma_1an = math.sqrt(sum((x - m) ** 2 for x in rendements) / (len(rendements) - 1)) * math.sqrt(252)
#     return f'''
# Option, Serie, Pf = env["cours.option"], env["cours.volatility"], env["cours.portfolio"]
# Option.search([("name", "like", "[démo]")]).unlink()
# Serie.search([("name", "like", "[démo]")]).unlink()
# Pf.search([("name", "like", "[démo]")]).unlink()
# env["cours.vol.prediction"].search([("name", "like", "[démo]")]).unlink()
# serie = Serie.create({{"name": "[démo] AAPL, clôtures {debut} → {fin}", "prices": "{", ".join(map(str, prix))}"}})
# ref = dict(S0=100.0, K=100.0, T=1.0, r=0.05, sigma=0.20, S_T=100.0)
# call = Option.create(dict(ref, name="[démo] Référence du cours : call", type="call"))
# put = Option.create(dict(ref, name="[démo] Référence du cours : put", type="put"))
# aapl = Option.create(dict(name="[démo] AAPL call à la monnaie, 30 jours", type="call", S0={p["S0"]:.4f}, K={round(p["S0"])}.0,
#                           S_T={p["S0"]:.4f}, T=round(30 / 365, 6), r={p["r"]:.6f}, sigma={sigma_1an:.6f}, volatility_id=serie.id))
# pf = Pf.create({{"name": "[démo] Portefeuille : 2 calls achetés, 1 put vendu"}})
# Option.create(dict(ref, name="[démo] PF call acheté", type="call", position="long", quantity=2.0, portfolio_id=pf.id))
# Option.create(dict(ref, name="[démo] PF put vendu", type="put", position="short", quantity=1.0, portfolio_id=pf.id))
# (call | put | aapl).action_calculer()
# env.cr.commit()
# for o in (call, put, aapl):
#     print(f"{{o.name}} | prix {{o.bs_price:.4f}} | Δ {{o.greeks_delta:.4f}} Γ {{o.greeks_gamma:.4f}} ν {{o.greeks_vega:.4f}} "
#           f"Θ {{o.greeks_theta:.4f}} ρ {{o.greeks_rho:.4f}} | σ {{o.sigma:.6f}} r {{o.r:.6f}}")
# print(f"{{pf.name}} | Delta total {{pf.delta_total:.4f}}")
# print("DEMO_OK")
# '''
# ▲ FIN SECTION S7-hiba


if __name__ == "__main__":
    print(script_demo())
