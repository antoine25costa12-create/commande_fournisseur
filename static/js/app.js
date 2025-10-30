// Panier en mémoire
let panier = [];

// --- Fonctions disponibles globalement ---
window.ajouterAuPanier = function(id, nom) {
  const item = panier.find(p => p.id === id);
  if (item) {
    item.qte += 1;
  } else {
    panier.push({ id, nom, qte: 1 });
  }
  afficherPanier();
};

window.modifierQuantite = function(id, delta) {
  const item = panier.find(p => p.id === id);
  if (!item) return;
  item.qte += delta;
  if (item.qte < 1) {
    panier = panier.filter(p => p.id !== id);
  }
  afficherPanier();
};

window.supprimerDuPanier = function(id) {
  panier = panier.filter(p => p.id !== id);
  afficherPanier();
};

// --- Rendu du panier ---
function afficherPanier() {
  const ul = document.getElementById("listePanier");
  ul.innerHTML = "";
  panier.forEach(item => {
    const li = document.createElement("li");
    li.innerHTML = `
      ${item.qte} x ${item.nom}
      <button onclick="modifierQuantite(${item.id}, 1)">+</button>
      <button onclick="modifierQuantite(${item.id}, -1)">-</button>
      <button onclick="supprimerDuPanier(${item.id})">Supprimer</button>
    `;
    ul.appendChild(li);
  });
  const btnGen = document.getElementById("genererCommande");
  const btnCopy = document.getElementById("copierCommande");
  const hasItems = panier.length > 0;
  btnGen.style.display = hasItems ? "inline-block" : "none";
  btnCopy.style.display = hasItems ? "inline-block" : "none";
}

// --- Boutons action ---
document.addEventListener("DOMContentLoaded", () => {
  console.log("app.js chargé");
  document.getElementById("genererCommande").addEventListener("click", () => {
    let mail = "Hello, notre commande semaine pro\n\n";
    panier.forEach(item => { mail += `-${item.qte} x ${item.nom}\n`; });
    document.getElementById("mailOutput").textContent = mail;
  });

  document.getElementById("copierCommande").addEventListener("click", () => {
    const text = document.getElementById("mailOutput").textContent;
    if (text) {
      navigator.clipboard.writeText(text).then(() => alert("Commande copiée !"));
    }
  });
});
