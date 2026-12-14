"""Section S7-assia : la prévision du jour est celle du notebook 03 et du bouton Odoo."""
import pytest

from sections import RACINE, exiger_section


def test_prevoir():
    exiger_section("tools/prevision_du_jour.py", "S7-assia", "docs/taches/assia_s7.md")
    from prevision_du_jour import prevoir
    p = prevoir(RACINE / "data/aapl_10y_fallback.csv", RACINE / "models/lstm_vol.npz")
    assert p["date"] == "2026-11-27" and p["spot"] == pytest.approx(358.54, abs=0.01) and p["horizon"] == 5
    assert p["sigma_lstm"] == pytest.approx(0.203785, abs=1e-5)       # notebook 03 : 0,203785 (NumPy = Keras)
    assert p["sigma_hist_1an"] == pytest.approx(0.249673, abs=1e-4)   # Odoo : σ historique de la série d'un an
