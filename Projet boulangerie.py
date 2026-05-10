import tkinter as tk
from tkinter import ttk, messagebox
import pulp

#      PLATEFORME DE GESTION DE BOULANGERIE

class Produit:
    def __init__(self, nom, prix, cout, farine, sucre, beurre, four):
        self.nom = nom
        self.prix = prix
        self.cout = cout
        self.farine = farine
        self.sucre = sucre
        self.beurre = beurre
        self.four = four

    def benefice(self):
        return self.prix - self.cout


# =========================================================
# DONNÉES DE LA BOULANGERIE
# =========================================================

produits = {
    "Pain": Produit("Pain", 12, 5, 2, 0.2, 0.1, 1),
    "Croissant": Produit("Croissant", 18, 7, 1, 0.5, 0.8, 1.5),
    "Gateau": Produit("Gateau", 35, 15, 3, 1, 1.5, 2),
    "Pizza": Produit("Pizza", 28, 12, 2.5, 0.3, 0.5, 1.8)
}

stock = {
    "farine": 500,
    "sucre": 200,
    "beurre": 150,
    "four": 300
}


# =========================================================
# FONCTION OPTIMISATION
# =========================================================

def optimiser_production():

    prob = pulp.LpProblem("Optimisation_Boulangerie", pulp.LpMaximize)

    # Variables
    x = {}

    for nom in produits:
        x[nom] = pulp.LpVariable(nom, lowBound=0)

    # Fonction objective
    prob += pulp.lpSum(
        produits[nom].benefice() * x[nom]
        for nom in produits
    )

    # Contraintes
    prob += pulp.lpSum(produits[n].farine * x[n] for n in produits) <= stock["farine"]
    prob += pulp.lpSum(produits[n].sucre * x[n] for n in produits) <= stock["sucre"]
    prob += pulp.lpSum(produits[n].beurre * x[n] for n in produits) <= stock["beurre"]
    prob += pulp.lpSum(produits[n].four * x[n] for n in produits) <= stock["four"]

    # Résolution
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    # Affichage résultats
    resultat_text.delete("1.0", tk.END)

    resultat_text.insert(tk.END, "=========== RESULTATS ===========\n\n")

    benefice_total = 0

    for nom in produits:
        quantite = x[nom].varValue
        benefice = quantite * produits[nom].benefice()

        benefice_total += benefice

        resultat_text.insert(
            tk.END,
            f"{nom} : {quantite:.2f} unités\n"
        )

        resultat_text.insert(
            tk.END,
            f"Bénéfice : {benefice:.2f} €\n\n"
        )

    resultat_text.insert(
        tk.END,
        f"\nBÉNÉFICE TOTAL : {benefice_total:.2f} €"
    )


# =========================================================
# FONCTION AFFICHER PRODUITS
# =========================================================

def afficher_produits():

    resultat_text.delete("1.0", tk.END)

    resultat_text.insert(tk.END, "=========== PRODUITS ===========\n\n")

    for nom, p in produits.items():

        texte = f"""
Produit : {nom}
Prix : {p.prix} €
Coût : {p.cout} €
Bénéfice : {p.benefice()} €
Farine : {p.farine} kg
Sucre : {p.sucre} kg
Beurre : {p.beurre} kg
Temps Four : {p.four} h
-----------------------------------------
"""

        resultat_text.insert(tk.END, texte)



# FONCTION AFFICHER STOCK


def afficher_stock():

    resultat_text.delete("1.0", tk.END)

    texte = f"""
=========== STOCK ===========

Farine : {stock['farine']} kg
Sucre : {stock['sucre']} kg
Beurre : {stock['beurre']} kg
Temps Four : {stock['four']} h
"""

    resultat_text.insert(tk.END, texte)


# =========================================================
# FACTURATION
# =========================================================

facture = []

def ajouter_facture():

    produit = produit_var.get()

    try:
        quantite = int(quantite_entry.get())

    except:
        messagebox.showerror("Erreur", "Quantité invalide")
        return

    prix = produits[produit].prix
    total = prix * quantite

    facture.append((produit, quantite, total))

    resultat_text.insert(
        tk.END,
        f"\nAjout : {produit} x {quantite} = {total} €"
    )


def afficher_facture():

    resultat_text.delete("1.0", tk.END)

    total_general = 0

    resultat_text.insert(tk.END, "=========== FACTURE ===========\n\n")

    for item in facture:

        resultat_text.insert(
            tk.END,
            f"{item[0]} x {item[1]} = {item[2]} €\n"
        )

        total_general += item[2]

    resultat_text.insert(
        tk.END,
        f"\nTOTAL : {total_general} €"
    )


# =========================================================
# INTERFACE PRINCIPALE
# =========================================================

fenetre = tk.Tk()

fenetre.title("Gestion Intelligente de Boulangerie")
fenetre.geometry("900x650")
fenetre.configure(bg="#f4e1c1")

# =========================================================
# TITRE
# =========================================================

titre = tk.Label(
    fenetre,
    text="PLATEFORME DE GESTION DE BOULANGERIE",
    font=("Arial", 20, "bold"),
    bg="#f4e1c1",
    fg="brown"
)

titre.pack(pady=15)

# =========================================================
# FRAME BOUTONS
# =========================================================

frame_btn = tk.Frame(fenetre, bg="#f4e1c1")
frame_btn.pack(pady=10)

btn1 = tk.Button(
    frame_btn,
    text="Afficher Produits",
    font=("Arial", 12),
    bg="#d2691e",
    fg="white",
    width=20,
    command=afficher_produits
)

btn1.grid(row=0, column=0, padx=10)

btn2 = tk.Button(
    frame_btn,
    text="Afficher Stock",
    font=("Arial", 12),
    bg="#8b4513",
    fg="white",
    width=20,
    command=afficher_stock
)

btn2.grid(row=0, column=1, padx=10)

btn3 = tk.Button(
    frame_btn,
    text="Optimiser Production",
    font=("Arial", 12),
    bg="#a0522d",
    fg="white",
    width=20,
    command=optimiser_production
)

btn3.grid(row=0, column=2, padx=10)

# =========================================================
# FRAME FACTURE
# =========================================================

frame_facture = tk.LabelFrame(
    fenetre,
    text="Facturation",
    font=("Arial", 12, "bold"),
    bg="#f4e1c1",
    fg="brown"
)

frame_facture.pack(pady=15, fill="x", padx=20)

# Produit
tk.Label(
    frame_facture,
    text="Produit",
    bg="#f4e1c1"
).grid(row=0, column=0, padx=10, pady=10)

produit_var = tk.StringVar()
combo = ttk.Combobox(
    frame_facture,
    textvariable=produit_var,
    values=list(produits.keys())
)

combo.grid(row=0, column=1)
combo.current(0)

# Quantité
tk.Label(
    frame_facture,
    text="Quantité",
    bg="#f4e1c1"
).grid(row=0, column=2, padx=10)

quantite_entry = tk.Entry(frame_facture)
quantite_entry.grid(row=0, column=3)

# Boutons facture
btn_ajout = tk.Button(
    frame_facture,
    text="Ajouter",
    bg="green",
    fg="white",
    command=ajouter_facture
)

btn_ajout.grid(row=0, column=4, padx=10)

btn_facture = tk.Button(
    frame_facture,
    text="Afficher Facture",
    bg="blue",
    fg="white",
    command=afficher_facture
)

btn_facture.grid(row=0, column=5, padx=10)

# =========================================================
# ZONE DE RESULTATS
# =========================================================

resultat_text = tk.Text(
    fenetre,
    width=100,
    height=25,
    font=("Consolas", 11),
    bg="white"
)

resultat_text.pack(pady=20)

# =========================================================
# LANCEMENT
# =========================================================

fenetre.mainloop()