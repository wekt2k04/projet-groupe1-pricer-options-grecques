"""Section S5-fatima : le contrôle de pricer accepte le nôtre et détecte une erreur invisible sur le cas du cours."""
import numpy as np

from sections import exiger_section

from pricing import bs_price, greeks


def test_verifier_pricer():
    exiger_section("tools/qualite.py", "S5-fatima", "docs/taches/fatima-ezzahraa_s5.md")
    from qualite import verifier_pricer
    assert verifier_pricer(bs_price, greeks) == []                    # notre pricer est conforme

    def greeks_faux(S, K, T, r, sigma, kind="call"):                  # Vega avec T au lieu de √T
        g = dict(greeks(S, K, T, r, sigma, kind))
        g["vega"] = g["vega"] * np.sqrt(T)
        return g
    ecarts = verifier_pricer(bs_price, greeks_faux)
    assert ecarts and all("vega" in e for e in ecarts)                # détecté, alors que T = 1 ne voit rien

    def prix_faux(S, K, T, r, sigma, kind="call"):                    # put sans actualisation du strike
        return bs_price(S, K, T, r, sigma, kind) + (K * (1 - np.exp(-r * T)) if kind == "put" else 0.0)
    assert any("parité" in e for e in verifier_pricer(prix_faux, greeks))
