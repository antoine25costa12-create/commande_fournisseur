from flask import Flask, render_template, request, jsonify
import json
from collections import defaultdict
import os

app = Flask(__name__)

# Mot de passe pour l'accès admin
ADMIN_PASSWORD = "admin123"

# --- Fonctions utilitaires ---

def charger_produits():
    if not os.path.exists("produits.json"):
        return []
    with open("produits.json", "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def sauvegarder_produits(produits):
    with open("produits.json", "w", encoding="utf-8") as f:
        json.dump(produits, f, ensure_ascii=False, indent=2)

# --- ROUTES PRINCIPALES ---

@app.route("/")
def accueil():
    """Page d'accueil principale"""
    return render_template("index.html")

@app.route("/commande")
def commande():
    """Page de commande principale"""
    produits = charger_produits()
    grouped = defaultdict(list)
    for p in produits:
        cat = p.get("categorie", "Autres")
        grouped[cat].append(p)
    return render_template("commande.html", categories=grouped)

# --- INTERFACE ADMIN ---

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        password = request.form.get("password")
        if password == ADMIN_PASSWORD:
            produits = charger_produits()
            return render_template("admin.html", produits=produits)
        else:
            return render_template("admin_login.html", error="Mot de passe incorrect")
    return render_template("admin_login.html")

# --- API PRODUITS ---

@app.route("/api/produits", methods=["GET"])
def get_produits():
    return jsonify(charger_produits())

@app.route("/api/produits", methods=["POST"])
def add_produit():
    data = request.json
    produits = charger_produits()
    new_id = max([p["id"] for p in produits], default=0) + 1
    produit = {
        "id": new_id,
        "nom": data.get("nom"),
        "categorie": data.get("categorie")
    }
    produits.append(produit)
    sauvegarder_produits(produits)
    return jsonify({"success": True, "produit": produit})

@app.route("/api/produits/<int:produit_id>", methods=["DELETE"])
def delete_produit(produit_id):
    produits = charger_produits()
    produits = [p for p in produits if p["id"] != produit_id]
    sauvegarder_produits(produits)
    return jsonify({"success": True})

# --- Lancement ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
