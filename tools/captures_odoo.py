"""Captures d'écran d'Odoo pour le rapport et les mini-comptes rendus (docs/captures/), en rejouant la démo.

Prérequis : base de démonstration remplie par tools/demo_odoo.py, Odoo lancé (docker compose up -d web),
Google Chrome installé et `pip install playwright` (le Chrome du poste est utilisé, aucun navigateur à télécharger).
Usage : python tools/captures_odoo.py [base] [identifiant] [mot de passe]      (défaut : g1_demo admin admin)
"""
import sys
import xmlrpc.client
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

URL = "http://localhost:8069"
BASE, LOGIN, MDP = (sys.argv[1:4] + ["g1_demo", "admin", "admin"][len(sys.argv[1:4]):])
SORTIE = Path(__file__).resolve().parents[1] / "docs" / "captures"
SORTIE.mkdir(parents=True, exist_ok=True)

uid = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common").authenticate(BASE, LOGIN, MDP, {})
objets = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")


def ident(modele, motif):
    ids = objets.execute_kw(BASE, uid, MDP, modele, "search", [[["name", "like", motif]]], {"limit": 1})
    if not ids:
        sys.exit(f"Aucun enregistrement « {motif} » dans {modele} : lancer d'abord tools/demo_odoo.py")
    return ids[0]


CALL = ident("cours.option", "Référence du cours : call")
AAPL = ident("cours.option", "AAPL call")
PF = ident("cours.portfolio", "Portefeuille")


def action(xmlid):
    """Identifiant d'une action Odoo du module (les vues liste ne se chargent pas sans leur action)."""
    res = objets.execute_kw(BASE, uid, MDP, "ir.model.data", "search_read",
                            [[["module", "=", "cours_derives"], ["name", "=", xmlid]]], {"fields": ["res_id"]})
    return res[0]["res_id"]


A_OPTION, A_PF, A_PREV = action("action_cours_option"), action("action_cours_portfolio"), action("action_cours_vol_prediction")


def attendre(page, selecteur):
    page.wait_for_selector(selecteur, timeout=20000)
    page.wait_for_timeout(1500)   # pas de « networkidle » : le bus de notifications d'Odoo garde une connexion ouverte


def capture(page, nom):
    page.mouse.move(5, 895)            # pas d'info-bulle sur la capture
    page.wait_for_timeout(400)
    page.screenshot(path=str(SORTIE / nom), full_page=True)
    rogner(SORTIE / nom)
    print("docs/captures/" + nom)


def rogner(chemin, marge=24):
    """Retire la bande vide du bas de la capture (fond uni d'Odoo), pour que le rapport montre le contenu en grand."""
    image = Image.open(chemin).convert("RGB")
    fond = Image.new("RGB", image.size, image.getpixel((image.width - 2, image.height - 2)))
    boite = ImageChops.difference(image, fond).getbbox()
    if boite:
        image.crop((0, 0, image.width, min(image.height, boite[3] + marge))).save(chemin)


with sync_playwright() as p:
    navigateur = p.chromium.launch(channel="chrome", headless=True)
    page = navigateur.new_page(viewport={"width": 1440, "height": 1300}, locale="fr-FR")
    page.goto(f"{URL}/web/login?db={BASE}")
    page.fill("input[name=login]", LOGIN)
    page.fill("input[name=password]", MDP)
    page.click("button[type=submit]")
    attendre(page, ".o_main_navbar")

    # S3 : le cas de référence du cours, après « Calculer »
    page.goto(f"{URL}/web#id={CALL}&model=cours.option&view_type=form&action={A_OPTION}")
    attendre(page, ".o_form_view button[name=action_calculer]")
    page.click("button[name=action_calculer]")
    attendre(page, ".o_form_view")
    capture(page, "s3_grecques.png")

    # S4 : courbe Delta(S) (vue graphique sur les 21 points créés par le bouton)
    page.click("button[name=action_voir_delta]")
    attendre(page, ".o_graph_view canvas")
    capture(page, "s4_courbe_delta.png")

    # S4 : vue liste des options avec les Grecques
    page.goto(f"{URL}/web#model=cours.option&view_type=list&action={A_OPTION}")
    attendre(page, ".o_list_view .o_data_row")
    capture(page, "s4_liste_options.png")

    # S4 : Delta du portefeuille
    page.goto(f"{URL}/web#id={PF}&model=cours.portfolio&view_type=form&action={A_PF}")
    attendre(page, ".o_form_view")
    page.click("a.nav-link:has-text('Options')")
    attendre(page, ".o_field_one2many .o_data_row")
    capture(page, "s4_portefeuille_delta.png")

    # S5 : le bouton déclenche le LSTM ; prix avec σ historique et avec σ prédite côte à côte
    page.goto(f"{URL}/web#id={AAPL}&model=cours.option&view_type=form&action={A_OPTION}")
    attendre(page, ".o_form_view button[name=action_predire_vol]")
    page.click("button[name=action_predire_vol]")
    attendre(page, ".o_form_view")
    capture(page, "s5_prediction.png")

    # S5 : historique des prévisions enregistrées par le bouton
    page.goto(f"{URL}/web#model=cours.vol.prediction&view_type=list&action={A_PREV}")
    attendre(page, ".o_list_view .o_data_row")
    capture(page, "s5_previsions_lstm.png")

    navigateur.close()
