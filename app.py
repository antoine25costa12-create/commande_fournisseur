from flask import Flask, render_template
import json
from collections import defaultdict

app = Flask(__name__)

def charger_produits():
    with open("produits.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def home():
    produits = charger_produits()  # <-- relu à chaque requête
    grouped = defaultdict(list)
    for p in produits:
        cat = p.get("categorie", "Autres")
        grouped[cat].append(p)
    return render_template("index.html", categories=grouped)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
