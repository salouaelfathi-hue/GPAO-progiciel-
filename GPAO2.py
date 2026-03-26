

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# Couleurs
BG      = "#EBF5FB"
MENU    = "#1565C0"
MHOVER  = "#0D47A1"
TITRE   = "#0D47A1"
BTN     = "#1976D2"
BADD    = "#1565C0"
BDEL    = "#C62828"
BEDIT   = "#2E7D32"
BLANC   = "#FFFFFF"
ROUGE   = "#C62828"
VERT    = "#2E7D32"
RAYURE  = "#DDEEFF"
ENTETE  = "#1565C0"

# Données (toutes vides au départ)
USERS   = [{"u":"admin","p":"souad"}]
ARTS    = []
CMDS    = []
PROD    = []
ACHAT   = []
MRP     = []
PDP     = []
MACH    = []
MO      = []
COMPTA  = []
RECEP   = []

def ouvrir_formulaire(parent, titre, champs):
    
    # 1) Calculer la hauteur nécessaire
    nb = len(champs)
    largeur = 520
    hauteur = 90 + nb * 62 + 80   # header + champs + boutons

    # 2) Créer la fenêtre avec la bonne taille dès le départ
    dlg = tk.Toplevel(parent)
    dlg.title(titre)
    dlg.configure(bg=BLANC)
    dlg.resizable(True, True)
    dlg.grab_set()

    # Centrer sur le parent
    parent.update_idletasks()
    px = parent.winfo_rootx() + parent.winfo_width()  // 2
    py = parent.winfo_rooty() + parent.winfo_height() // 2
    x  = px - largeur  // 2
    y  = py - hauteur  // 2
    dlg.geometry(f"{largeur}x{hauteur}+{x}+{y}")

    # 3) En-tête
    hdr = tk.Frame(dlg, bg=TITRE, height=44)
    hdr.pack(fill="x")
    hdr.pack_propagate(False)
    tk.Label(hdr, text=titre, font=("Arial", 13, "bold"),
             fg=BLANC, bg=TITRE).pack(side="left", padx=16, pady=8)

    # 4) Corps avec grille
    body = tk.Frame(dlg, bg=BLANC)
    body.pack(fill="both", expand=True, padx=20, pady=10)
    body.columnconfigure(1, weight=1)

    widgets = {}
    for row_idx, ch in enumerate(champs):
        label   = ch[0]
        defaut  = ch[1] if len(ch) > 1 else ""
        options = ch[2] if len(ch) > 2 else None

        # Label
        tk.Label(body, text=label + " :",
                 font=("Arial", 10, "bold"),
                 fg="#1a1a1a", bg=BLANC,
                 anchor="w"
                 ).grid(row=row_idx, column=0,
                        sticky="w", padx=(0, 14), pady=6)

        # Widget de saisie
        if options:
            var = tk.StringVar(value=str(defaut))
            widget = ttk.Combobox(body,
                                  textvariable=var,
                                  values=options,
                                  state="readonly",
                                  font=("Arial", 11))
            widget.grid(row=row_idx, column=1,
                        sticky="ew", ipady=4, pady=6)
            widgets[label] = var
        else:
            widget = tk.Entry(body,
                              font=("Arial", 11),
                              bg="#F0F7FF",
                              fg="#111111",
                              relief="solid", bd=1,
                              insertbackground="#111111")
            widget.insert(0, str(defaut))
            widget.grid(row=row_idx, column=1,
                        sticky="ew", ipady=6, pady=6)
            widgets[label] = widget

    # 5) Boutons
    sep = tk.Frame(dlg, bg="#BBDEFB", height=1)
    sep.pack(fill="x", padx=20)

    bar = tk.Frame(dlg, bg=BLANC)
    bar.pack(fill="x", padx=20, pady=12)

    result = [None]

    def _save():
        data = {}
        for k, w in widgets.items():
            data[k] = w.get().strip()
        result[0] = data
        dlg.destroy()

    def _cancel():
        dlg.destroy()

    tk.Button(bar, text="  Enregistrer",
              font=("Arial", 11, "bold"),
              fg=BLANC, bg=BADD,
              relief="flat", cursor="hand2",
              padx=16, pady=8,
              command=_save
              ).pack(side="left", fill="x", expand=True, padx=(0, 8))

    tk.Button(bar, text="Annuler",
              font=("Arial", 11),
              fg=BLANC, bg="#888",
              relief="flat", cursor="hand2",
              padx=16, pady=8,
              command=_cancel
              ).pack(side="left", fill="x", expand=True)

    dlg.wait_window()
    return result[0]


#  ÉCRAN DE CONNEXION
class Connexion:
    def __init__(self, root):
        self.root  = root
        self.tries = 0
        root.title("GPAO — Connexion")
        root.geometry("400x460")
        root.configure(bg=BG)
        root.resizable(False, False)
        root.eval("tk::PlaceWindow . center")
        self._build()

    def _build(self):
        carte = tk.Frame(self.root, bg=BLANC,
                         highlightbackground=TITRE,
                         highlightthickness=2)
        carte.place(relx=.5, rely=.5, anchor="center",
                    width=320, height=380)

        tk.Label(carte, text=" ", font=("Arial", 48), bg=BLANC).pack(pady=(22, 4))
        tk.Label(carte, text="GPAO Dynamique",
                 font=("Arial", 15, "bold"),
                 fg=TITRE, bg=BLANC).pack()
        tk.Label(carte, text="Système de Gestion de Production",
                 font=("Arial", 9), fg="gray", bg=BLANC).pack(pady=(2, 18))

        for lbl, attr, kw in [
            ("Utilisateur",  "eu", {}),
            ("Mot de passe", "ep", {"show": "●"}),
        ]:
            tk.Label(carte, text=lbl,
                     font=("Arial", 10, "bold"),
                     fg="#333", bg=BLANC,
                     anchor="w").pack(fill="x", padx=28)
            e = tk.Entry(carte, font=("Arial", 12),
                         relief="solid", bd=1, bg=BG, **kw)
            e.pack(fill="x", padx=28, ipady=6, pady=(2, 10))
            setattr(self, attr, e)

        self.eu.insert(0, "admin")
        self.ep.bind("<Return>", lambda _: self._login())

        tk.Button(carte, text="Se Connecter",
                  font=("Arial", 12, "bold"),
                  fg=BLANC, bg=BTN,
                  relief="flat", cursor="hand2",
                  command=self._login
                  ).pack(fill="x", padx=28, ipady=8)

        self.msg = tk.Label(carte, text="",
                            font=("Arial", 9),
                            fg=ROUGE, bg=BLANC)
        self.msg.pack(pady=6)

    def _login(self):
        u = self.eu.get().strip()
        p = self.ep.get().strip()
        for usr in USERS:
            if usr["u"] == u and usr["p"] == p:
                self.root.destroy()
                lancer_app()
                return
        self.tries += 1
        if self.tries >= 3:
            messagebox.showerror("Bloqué",
                                 "3 tentatives échouées. Fermeture.")
            self.root.destroy()
            return
        self.msg.config(
            text=f" Identifiants incorrects  ({3 - self.tries} essai(s) restant(s))")
        self.ep.delete(0, tk.END)

#  APPLICATION PRINCIPALE

class App:
    def __init__(self, root):
        self.root = root
        root.title("GPAO Dynamique")
        root.configure(bg=BG)
        root.state("zoomed")
        self._build()
        self._page("accueil")

    # squelette
    def _build(self):
        # barre haut
        top = tk.Frame(self.root, bg=TITRE, height=48)
        top.pack(fill="x"); top.pack_propagate(False)
        tk.Label(top, text=" GPAO — Gestion de Production Assistée",
                 font=("Arial", 15, "bold"),
                 fg=BLANC, bg=TITRE).pack(side="left", padx=18)
        tk.Label(top, text=datetime.now().strftime(" %d/%m/%Y  %H:%M"),
                 font=("Arial", 10), fg="#AED6F1",
                 bg=TITRE).pack(side="right", padx=18)

        # corps
        corps = tk.Frame(self.root, bg=BG)
        corps.pack(fill="both", expand=True)

        # sidebar
        side = tk.Frame(corps, bg=MENU, width=198)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)

        tk.Label(side, text="NAVIGATION",
                 font=("Arial", 8, "bold"),
                 fg="#90CAF9", bg=MENU).pack(pady=(14, 3))
        tk.Frame(side, bg="#4FC3F7", height=1).pack(fill="x", padx=10)

        pages = [
            ("  Accueil",           "accueil"),
            ("  Articles",          "articles"),
            ("  Stocks",            "stocks"),
            ("  Commandes",         "commandes"),
            ("  Production",        "production"),
            ("  Achats",            "achats"),
            ("  MRP",               "mrp"),
            ("  PDP",               "pdp"),
            ("  Machines",          "machines"),
            ("  Main d'Œuvre",      "mainoeuvre"),
            ("  Comptabilité",      "comptabilite"),
            ("  Réceptions",        "receptions"),
        ]
        for txt, key in pages:
            b = tk.Button(side, text=txt,
                          font=("Arial", 11),
                          fg=BLANC, bg=MENU,
                          relief="flat", anchor="w",
                          padx=12, pady=7,
                          cursor="hand2",
                          activebackground=MHOVER,
                          command=lambda k=key: self._page(k))
            b.pack(fill="x", pady=1)
            b.bind("<Enter>", lambda e, w=b: w.config(bg=MHOVER))
            b.bind("<Leave>", lambda e, w=b: w.config(bg=MENU))

        tk.Frame(side, bg="#4FC3F7", height=1).pack(fill="x", padx=10, pady=5)
        tk.Button(side, text="  Déconnexion",
                  font=("Arial", 11),
                  fg=BLANC, bg="#B71C1C",
                  relief="flat", anchor="w",
                  padx=12, pady=7, cursor="hand2",
                  command=self._logout
                  ).pack(fill="x", side="bottom", pady=8)

        # zone contenu
        self.zone = tk.Frame(corps, bg=BG)
        self.zone.pack(fill="both", expand=True)

    def _clear(self):
        for w in self.zone.winfo_children():
            w.destroy()

    def _page(self, key):
        self._clear()
        {
            "accueil":     self.p_accueil,
            "articles":    self.p_articles,
            "stocks":      self.p_stocks,
            "commandes":   self.p_commandes,
            "production":  self.p_production,
            "achats":      self.p_achats,
            "mrp":         self.p_mrp,
            "pdp":         self.p_pdp,
            "machines":    self.p_machines,
            "mainoeuvre":  self.p_mainoeuvre,
            "comptabilite":self.p_comptabilite,
            "receptions":  self.p_receptions,
        }.get(key, self.p_accueil)()

    def _logout(self):
        if messagebox.askyesno("Déconnexion",
                               "Voulez-vous vous déconnecter ?"):
            self.root.destroy()
            demarrer()

    # helpers UI
    def _header(self, ico, titre, sous=""):
        f = tk.Frame(self.zone, bg=BLANC,
                     highlightbackground=TITRE,
                     highlightthickness=1)
        f.pack(fill="x", padx=16, pady=(14, 4))
        tk.Label(f, text=f"{ico}  {titre}",
                 font=("Arial", 15, "bold"),
                 fg=TITRE, bg=BLANC
                 ).pack(side="left", padx=14, pady=8)
        if sous:
            tk.Label(f, text=sous,
                     font=("Arial", 10), fg="gray",
                     bg=BLANC).pack(side="right", padx=14)

    def _bar(self, ajouter=None, modifier=None, supprimer=None):
        f = tk.Frame(self.zone, bg=BG)
        f.pack(fill="x", padx=16, pady=4)
        if ajouter:
            tk.Button(f, text="  Ajouter",
                      font=("Arial", 10, "bold"),
                      fg=BLANC, bg=BADD,
                      relief="flat", cursor="hand2",
                      padx=12, pady=5,
                      command=ajouter
                      ).pack(side="left", padx=(0, 5))
        if modifier:
            tk.Button(f, text=" Modifier",
                      font=("Arial", 10, "bold"),
                      fg=BLANC, bg=BEDIT,
                      relief="flat", cursor="hand2",
                      padx=12, pady=5,
                      command=modifier
                      ).pack(side="left", padx=(0, 5))
        if supprimer:
            tk.Button(f, text="  Supprimer",
                      font=("Arial", 10, "bold"),
                      fg=BLANC, bg=BDEL,
                      relief="flat", cursor="hand2",
                      padx=12, pady=5,
                      command=supprimer
                      ).pack(side="left")

    def _tableau(self, colonnes, lignes):
        """colonnes = [(nom, largeur), ...]  |  Retourne le Treeview."""
        f = tk.Frame(self.zone, bg=BG)
        f.pack(fill="both", expand=True, padx=16, pady=4)

        sy = ttk.Scrollbar(f, orient="vertical")
        sx = ttk.Scrollbar(f, orient="horizontal")

        s = ttk.Style()
        s.theme_use("default")
        s.configure("T.Treeview.Heading",
                    font=("Arial", 10, "bold"),
                    background=ENTETE, foreground=BLANC)
        s.configure("T.Treeview",
                    font=("Arial", 10), rowheight=30,
                    background=BLANC, fieldbackground=BLANC)
        s.map("T.Treeview", background=[("selected", BTN)])

        tv = ttk.Treeview(f,
                          columns=[c[0] for c in colonnes],
                          show="headings",
                          style="T.Treeview",
                          yscrollcommand=sy.set,
                          xscrollcommand=sx.set)

        for nom, larg in colonnes:
            tv.heading(nom, text=nom)
            tv.column(nom, width=larg, anchor="center", minwidth=40)

        for i, ligne in enumerate(lignes):
            tv.insert("", "end", values=ligne,
                      tags=("p" if i % 2 == 0 else "i",))

        tv.tag_configure("p", background=BLANC)
        tv.tag_configure("i", background=RAYURE)

        # Couleurs spéciales
        for item in tv.get_children():
            vals = [str(v) for v in tv.item(item, "values")]
            for v in vals:
                if v == "Stock Faible":
                    tv.item(item, tags=("alerte",)); break
                if v == "Bien":
                    tv.item(item, tags=("ok",)); break
                if v in ("En panne", "En retard", "Annulée"):
                    tv.item(item, tags=("warn",)); break
        tv.tag_configure("alerte",
                         background="#FFEBEE", foreground=ROUGE)
        tv.tag_configure("ok",
                         background="#E8F5E9", foreground=VERT)
        tv.tag_configure("warn",
                         background="#FFF3E0", foreground="#E65100")

        sy.config(command=tv.yview)
        sx.config(command=tv.xview)
        sy.pack(side="right", fill="y")
        sx.pack(side="bottom", fill="x")
        tv.pack(fill="both", expand=True)
        return tv

    def _idx(self, tv):
        """Index de la ligne sélectionnée, ou -1."""
        sel = tv.selection()
        if not sel:
            messagebox.showwarning("Sélection",
                                   "Sélectionnez d'abord une ligne.")
            return -1
        return tv.index(sel[0])

    def _noms(self):
        return [a["nom"] for a in ARTS] if ARTS else ["(aucun article)"]

    # PAGES 

    # Accueil
    def p_accueil(self):
        self._header( "Tableau de Bord", "Aperçu en temps réel")
        al = sum(1 for a in ARTS if a["s"] < a["sm"])
        ca = sum(float(c["mt"]) for c in COMPTA if float(c["mt"]) > 0)
        kpis = [
            ("Articles",     len(ARTS),   BTN),
            ("Commandes",    len(CMDS),   "#1565C0"),
            ("OF en cours",  sum(1 for p in PROD if p["st"]=="En cours"), "#0277BD"),
            ("Alertes stock",al,           ROUGE),
            ("Machines",     len(MACH),   "#6A1B9A"),
            ("CA (DH)",      f"{ca:,.0f}", VERT),
        ]
        row = tk.Frame(self.zone, bg=BG)
        row.pack(fill="x", padx=16, pady=10)
        for lbl, val, col in kpis:
            c = tk.Frame(row, bg=BLANC,
                         highlightbackground=col,
                         highlightthickness=2)
            c.pack(side="left", fill="both",
                   expand=True, padx=5)
            tk.Label(c, text=str(val),
                     font=("Arial", 22, "bold"),
                     fg=col, bg=BLANC).pack(pady=(12, 4))
            tk.Label(c, text=lbl,
                     font=("Arial", 9),
                     fg="#555", bg=BLANC).pack(pady=(0, 12))

        self._header( "Dernières Commandes")
        cols = [("ID",80),("Client",150),("Produit",170),
                ("Qté",55),("Livraison",110),("Statut",100)]
        data = [(c["id"],c["cl"],c["pr"],c["qt"],
                 c["dl"],c["st"]) for c in CMDS[-8:]]
        self._tableau(cols, data)

    # Articles
    def p_articles(self):
        self._header( "Articles", f"{len(ARTS)} article(s)")
        tv = [None]
        def rf(): self._clear(); self.p_articles()

        def ajouter():
            d = ouvrir_formulaire(self.root, "Ajouter un Article", [
                ("Référence",     ""),
                ("Désignation",   ""),
                ("Catégorie",     "Matière première",
                 ["Matière première","Produit fini",
                  "Emballage","Semi-fini"]),
                ("Prix unitaire", ""),
                ("Stock actuel",  "0"),
                ("Stock minimum", "0"),
            ])
            if not d: return
            ARTS.append({
                "ref": d["Référence"],
                "nom": d["Désignation"],
                "cat": d["Catégorie"],
                "px":  d["Prix unitaire"],
                "s":   _i(d["Stock actuel"]),
                "sm":  _i(d["Stock minimum"]),
            }); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            a = ARTS[i]
            d = ouvrir_formulaire(self.root, "Modifier l'Article", [
                ("Référence",     a["ref"]),
                ("Désignation",   a["nom"]),
                ("Catégorie",     a["cat"],
                 ["Matière première","Produit fini",
                  "Emballage","Semi-fini"]),
                ("Prix unitaire", a["px"]),
                ("Stock actuel",  str(a["s"])),
                ("Stock minimum", str(a["sm"])),
            ])
            if not d: return
            ARTS[i] = {
                "ref": d["Référence"],
                "nom": d["Désignation"],
                "cat": d["Catégorie"],
                "px":  d["Prix unitaire"],
                "s":   _i(d["Stock actuel"]),
                "sm":  _i(d["Stock minimum"]),
            }; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer",
                    f"Supprimer «{ARTS[i]['nom']}» ?"):
                ARTS.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols = [("Réf.",95),("Désignation",175),("Catégorie",135),
                ("Prix",85),("Stock",80),("Stock Min",85),("État",115)]
        data = [(a["ref"],a["nom"],a["cat"],a["px"],
                 a["s"],a["sm"],
                 "Stock Faible" if a["s"]<a["sm"] else "Bien")
                for a in ARTS]
        tv[0] = self._tableau(cols, data)

    # Stocks
    def p_stocks(self):
        n = sum(1 for a in ARTS if a["s"] < a["sm"])
        sous = f" {n} alerte(s) !" if n else " Tous les stocks sont corrects"
        self._header( "Stocks", sous)
        tv = [None]

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            a = ARTS[i]
            d = ouvrir_formulaire(self.root,
                    f"Mettre à jour : {a['nom']}", [
                ("Stock actuel",  str(a["s"])),
                ("Stock minimum", str(a["sm"])),
            ])
            if not d: return
            ARTS[i]["s"]  = _i(d["Stock actuel"])
            ARTS[i]["sm"] = _i(d["Stock minimum"])
            self._clear(); self.p_stocks()

        self._bar(modifier=modifier)
        cols = [("Réf.",95),("Article",195),("Stock Actuel",120),
                ("Stock Minimum",120),("État",115)]
        data = [(a["ref"],a["nom"],a["s"],a["sm"],
                 "Stock Faible" if a["s"]<a["sm"] else "Bien")
                for a in ARTS]
        tv[0] = self._tableau(cols, data)

    # Commandes 
    def p_commandes(self):
        self._header("Commandes Clients",f"{len(CMDS)} commande(s)")
        tv = [None]
        def rf(): self._clear(); self.p_commandes()

        def ajouter():
            d = ouvrir_formulaire(self.root, "Nouvelle Commande Client", [
                ("ID Commande",    f"CMD{len(CMDS)+1:03d}"),
                ("Client",         ""),
                ("Produit",        self._noms()[0], self._noms()),
                ("Quantité",       ""),
                ("Date Commande",  _today()),
                ("Date Livraison", ""),
                ("Statut",         "En attente",
                 ["En attente","En cours","Livrée","Annulée"]),
            ])
            if not d: return
            CMDS.append({"id":d["ID Commande"],"cl":d["Client"],
                "pr":d["Produit"],"qt":d["Quantité"],
                "dc":d["Date Commande"],"dl":d["Date Livraison"],
                "st":d["Statut"]}); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            c = CMDS[i]
            d = ouvrir_formulaire(self.root, "Modifier Commande", [
                ("ID Commande",    c["id"]),
                ("Client",         c["cl"]),
                ("Produit",        c["pr"], self._noms()),
                ("Quantité",       str(c["qt"])),
                ("Date Commande",  c["dc"]),
                ("Date Livraison", c["dl"]),
                ("Statut",         c["st"],
                 ["En attente","En cours","Livrée","Annulée"]),
            ])
            if not d: return
            CMDS[i] = {"id":d["ID Commande"],"cl":d["Client"],
                "pr":d["Produit"],"qt":d["Quantité"],
                "dc":d["Date Commande"],"dl":d["Date Livraison"],
                "st":d["Statut"]}; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer cette commande ?"):
                CMDS.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols = [("ID",80),("Client",148),("Produit",168),("Qté",55),
                ("Date Cmd",108),("Date Livraison",108),("Statut",98)]
        data = [(c["id"],c["cl"],c["pr"],c["qt"],
                 c["dc"],c["dl"],c["st"]) for c in CMDS]
        tv[0] = self._tableau(cols, data)

    #  Production 
    def p_production(self):
        self._header("Ordres de Fabrication",f"{len(PROD)} ordre(s)")
        tv = [None]
        def rf(): self._clear(); self.p_production()

        def ajouter():
            d = ouvrir_formulaire(self.root, "Nouvel Ordre de Fabrication",[
                ("N° OF",       f"OF{len(PROD)+1:03d}"),
                ("Article",     self._noms()[0], self._noms()),
                ("Quantité",    ""),
                ("Date Début",  _today()),
                ("Date Fin",    ""),
                ("Statut",      "Planifié",
                 ["Planifié","En cours","Terminé","En retard"]),
            ])
            if not d: return
            PROD.append({"of":d["N° OF"],"ar":d["Article"],
                "qt":d["Quantité"],"dd":d["Date Début"],
                "df":d["Date Fin"],"st":d["Statut"]}); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            p = PROD[i]
            d = ouvrir_formulaire(self.root, "Modifier Ordre",[
                ("N° OF",       p["of"]),
                ("Article",     p["ar"], self._noms()),
                ("Quantité",    str(p["qt"])),
                ("Date Début",  p["dd"]),
                ("Date Fin",    p["df"]),
                ("Statut",      p["st"],
                 ["Planifié","En cours","Terminé","En retard"]),
            ])
            if not d: return
            PROD[i] = {"of":d["N° OF"],"ar":d["Article"],
                "qt":d["Quantité"],"dd":d["Date Début"],
                "df":d["Date Fin"],"st":d["Statut"]}; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer cet ordre ?"):
                PROD.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols = [("N° OF",80),("Article",178),("Quantité",78),
                ("Date Début",108),("Date Fin",108),("Statut",108)]
        data = [(p["of"],p["ar"],p["qt"],
                 p["dd"],p["df"],p["st"]) for p in PROD]
        tv[0] = self._tableau(cols, data)

    # Achats
    def p_achats(self):
        self._header("Achats / Fournisseurs",f"{len(ACHAT)} commande(s)")
        tv = [None]
        def rf(): self._clear(); self.p_achats()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Nouvelle Commande Fournisseur",[
                ("ID Achat",      f"ACH{len(ACHAT)+1:03d}"),
                ("Article",       self._noms()[0], self._noms()),
                ("Quantité",      ""),
                ("Fournisseur",   ""),
                ("Date Livraison",""),
                ("Prix d'achat",  ""),
                ("Statut",        "En attente",
                 ["En attente","En cours","Terminé","Non démarré"]),
                ("Reçu",          "Non",["Non","Oui"]),
            ])
            if not d: return
            ACHAT.append({"id":d["ID Achat"],"ar":d["Article"],
                "qt":d["Quantité"],"fo":d["Fournisseur"],
                "dl":d["Date Livraison"],"px":d["Prix d'achat"],
                "st":d["Statut"],"rc":d["Reçu"]}); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            a = ACHAT[i]
            d = ouvrir_formulaire(self.root,"Modifier Achat",[
                ("ID Achat",      a["id"]),
                ("Article",       a["ar"], self._noms()),
                ("Quantité",      str(a["qt"])),
                ("Fournisseur",   a["fo"]),
                ("Date Livraison",a["dl"]),
                ("Prix d'achat",  a["px"]),
                ("Statut",        a["st"],
                 ["En attente","En cours","Terminé","Non démarré"]),
                ("Reçu",          a["rc"],["Non","Oui"]),
            ])
            if not d: return
            ACHAT[i] = {"id":d["ID Achat"],"ar":d["Article"],
                "qt":d["Quantité"],"fo":d["Fournisseur"],
                "dl":d["Date Livraison"],"px":d["Prix d'achat"],
                "st":d["Statut"],"rc":d["Reçu"]}; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                ACHAT.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols=[("ID",72),("Article",148),("Qté",52),("Fournisseur",138),
              ("Livraison",108),("Prix",88),("Statut",108),("Reçu",52)]
        data=[(a["id"],a["ar"],a["qt"],a["fo"],
               a["dl"],a["px"],a["st"],a["rc"]) for a in ACHAT]
        tv[0]=self._tableau(cols,data)

    # MRP 
    def p_mrp(self):
        self._header("MRP — Calcul des Besoins",
                     "Besoin Net = Besoin Brut − Stock Disponible")
        tv = [None]
        def rf(): self._clear(); self.p_mrp()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Ajouter ligne MRP",[
                ("Article",          self._noms()[0], self._noms()),
                ("Besoin Brut",       ""),
                ("Stock Disponible",  ""),
            ])
            if not d: return
            bb=_i(d["Besoin Brut"]); sd=_i(d["Stock Disponible"])
            bn=max(0,bb-sd)
            MRP.append({"ar":d["Article"],"bb":bb,"sd":sd,"bn":bn,
                "cm":"Oui" if bn>0 else "Non"}); rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                MRP.pop(i); rf()

        for m in MRP:
            m["bn"]=max(0,_i(m["bb"])-_i(m["sd"]))
            m["cm"]="Oui" if m["bn"]>0 else "Non"

        self._bar(ajouter, supprimer=supprimer)
        cols=[("Article",198),("Besoin Brut",108),("Stock Dispo.",108),
              ("Besoin Net",98),("À Commander ?",118)]
        data=[(m["ar"],m["bb"],m["sd"],m["bn"],m["cm"]) for m in MRP]
        tv[0]=self._tableau(cols,data)
        tk.Label(self.zone,
                 text=" Besoin Net = max(0, Besoin Brut − Stock Disponible)",
                 font=("Arial",9),fg="gray",bg=BG).pack(pady=3)

    # PDP 
    def p_pdp(self):
        self._header("Plan Directeur de Production",
                     f"{len(PDP)} ligne(s)")
        tv = [None]
        def rf(): self._clear(); self.p_pdp()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Ajouter ligne PDP",[
                ("Mois (AAAA-MM)",       datetime.now().strftime("%Y-%m")),
                ("Article",              self._noms()[0], self._noms()),
                ("Prévision Vente",       ""),
                ("Capacité Machine (h)",  ""),
                ("Capacité MO (h)",       ""),
                ("Besoin Brut",           ""),
                ("Quantité Planifiée",    ""),
            ])
            if not d: return
            PDP.append({"mo":d["Mois (AAAA-MM)"],"ar":d["Article"],
                "pv":d["Prévision Vente"],"cm":d["Capacité Machine (h)"],
                "co":d["Capacité MO (h)"],"bb":d["Besoin Brut"],
                "qp":d["Quantité Planifiée"]}); rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                PDP.pop(i); rf()

        self._bar(ajouter, supprimer=supprimer)
        cols=[("Mois",90),("Article",168),("Prévision",88),
              ("Cap.Machine",100),("Cap.MO",88),
              ("Besoin Brut",98),("Qté Planif.",98)]
        data=[(p["mo"],p["ar"],p["pv"],p["cm"],
               p["co"],p["bb"],p["qp"]) for p in PDP]
        tv[0]=self._tableau(cols,data)

    # Machines 
    def p_machines(self):
        self._header("Machines",f"{len(MACH)} machine(s)")
        tv = [None]
        def rf(): self._clear(); self.p_machines()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Ajouter une Machine",[
                ("ID",           f"M{len(MACH)+1:03d}"),
                ("Nom",          ""),
                ("Type",         ""),
                ("État",         "En marche",
                 ["En marche","Occupée","En panne","Maintenance"]),
                ("Coût horaire", ""),
            ])
            if not d: return
            MACH.append({"id":d["ID"],"nm":d["Nom"],"ty":d["Type"],
                "et":d["État"],"ch":d["Coût horaire"]}); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            m = MACH[i]
            d = ouvrir_formulaire(self.root,"Modifier Machine",[
                ("ID",           m["id"]),
                ("Nom",          m["nm"]),
                ("Type",         m["ty"]),
                ("État",         m["et"],
                 ["En marche","Occupée","En panne","Maintenance"]),
                ("Coût horaire", m["ch"]),
            ])
            if not d: return
            MACH[i]={"id":d["ID"],"nm":d["Nom"],"ty":d["Type"],
                "et":d["État"],"ch":d["Coût horaire"]}; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                MACH.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols=[("ID",78),("Nom",198),("Type",128),("État",108),("Coût/h",88)]
        data=[(m["id"],m["nm"],m["ty"],m["et"],m["ch"]) for m in MACH]
        tv[0]=self._tableau(cols,data)

    # Main d'Œuvre 
    def p_mainoeuvre(self):
        self._header("Main d'Œuvre",f"{len(MO)} employé(s)")
        tv = [None]
        def rf(): self._clear(); self.p_mainoeuvre()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Ajouter un Employé",[
                ("ID",               str(len(MO)+1)),
                ("Nom",              ""),
                ("Poste",            ""),
                ("Disponibilité",    "Disponible",
                 ["Disponible","Absent","En congé"]),
                ("Salaire Horaire",  ""),
            ])
            if not d: return
            MO.append({"id":d["ID"],"nm":d["Nom"],"po":d["Poste"],
                "di":d["Disponibilité"],"sh":d["Salaire Horaire"]}); rf()

        def modifier():
            i = self._idx(tv[0])
            if i < 0: return
            e = MO[i]
            d = ouvrir_formulaire(self.root,"Modifier Employé",[
                ("ID",               e["id"]),
                ("Nom",              e["nm"]),
                ("Poste",            e["po"]),
                ("Disponibilité",    e["di"],
                 ["Disponible","Absent","En congé"]),
                ("Salaire Horaire",  e["sh"]),
            ])
            if not d: return
            MO[i]={"id":d["ID"],"nm":d["Nom"],"po":d["Poste"],
                "di":d["Disponibilité"],"sh":d["Salaire Horaire"]}; rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                MO.pop(i); rf()

        self._bar(ajouter, modifier, supprimer)
        cols=[("ID",48),("Nom",158),("Poste",158),
              ("Disponibilité",118),("Salaire/h",98)]
        data=[(e["id"],e["nm"],e["po"],e["di"],e["sh"]) for e in MO]
        tv[0]=self._tableau(cols,data)

    # Comptabilité 
    def p_comptabilite(self):
        solde = sum(float(c["mt"]) for c in COMPTA)
        sg    = "+" if solde >= 0 else ""
        self._header("Comptabilité",
                     f"Solde : {sg}{solde:,.2f} DH")
        tv = [None]
        def rf(): self._clear(); self.p_comptabilite()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Nouvelle Écriture Comptable",[
                ("N° Écriture",  f"C{len(COMPTA)+1:03d}"),
                ("Type",         "Vente",
                 ["Vente","Achat","Salaire","Charge",
                  "Investissement","Remboursement","Autre"]),
                ("Montant (DH)", ""),
                ("Description",  ""),
                ("Date",         _today()),
            ])
            if not d: return
            mt = _f(d["Montant (DH)"])
            if d["Type"] in ("Achat","Salaire","Charge","Investissement"):
                mt = -abs(mt)
            COMPTA.append({"nu":d["N° Écriture"],"ty":d["Type"],
                "mt":mt,"de":d["Description"],"da":d["Date"]}); rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer cette écriture ?"):
                COMPTA.pop(i); rf()

        self._bar(ajouter, supprimer=supprimer)
        cols=[("N°",62),("Type",108),("Montant (DH)",128),
              ("Description",198),("Date",98)]
        data=[(c["nu"],c["ty"],f"{float(c['mt']):+,.2f}",
               c["de"],c["da"]) for c in COMPTA]
        tv[0]=self._tableau(cols,data)

        col = VERT if solde >= 0 else ROUGE
        tk.Label(self.zone,
                 text=f"  Solde Total : {sg}{solde:,.2f} DH  ",
                 font=("Arial",12,"bold"), fg=col,
                 bg=BLANC, relief="solid", bd=1,
                 padx=10).pack(anchor="e", padx=18, pady=6)

    # Réceptions 
    def p_receptions(self):
        self._header("Réceptions Fournisseurs",
                     f"{len(RECEP)} réception(s)")
        tv = [None]
        def rf(): self._clear(); self.p_receptions()

        def ajouter():
            d = ouvrir_formulaire(self.root,"Nouvelle Réception",[
                ("ID Réception",     f"R{len(RECEP)+1:03d}"),
                ("Article",          self._noms()[0], self._noms()),
                ("Qté Reçue",        ""),
                ("Qté Conforme",     ""),
                ("Qté Non Conforme", ""),
                ("Date",             _today()),
                ("Qualité",          "Bon",
                 ["Bon","Moyenne","Mauvais"]),
                ("Statut",           "Réception Complète",
                 ["Réception Complète","Réception Partielle","Refus"]),
            ])
            if not d: return
            RECEP.append({"id":d["ID Réception"],"ar":d["Article"],
                "qr":d["Qté Reçue"],"qc":d["Qté Conforme"],
                "qn":d["Qté Non Conforme"],"da":d["Date"],
                "qu":d["Qualité"],"st":d["Statut"]}); rf()

        def supprimer():
            i = self._idx(tv[0])
            if i < 0: return
            if messagebox.askyesno("Supprimer","Supprimer ?"):
                RECEP.pop(i); rf()

        self._bar(ajouter, supprimer=supprimer)
        cols=[("ID",62),("Article",158),("Reçue",72),("Conforme",78),
              ("Non Conf.",82),("Date",98),("Qualité",78),("Statut",148)]
        data=[(r["id"],r["ar"],r["qr"],r["qc"],
               r["qn"],r["da"],r["qu"],r["st"]) for r in RECEP]
        tv[0]=self._tableau(cols,data)


#  UTILITAIRES
def _i(v):
    try:    return int(str(v).strip())
    except: return 0

def _f(v):
    try:    return float(str(v).strip())
    except: return 0.0

def _today():
    return datetime.now().strftime("%Y-%m-%d")

#  DÉMARRAGE
def lancer_app():
    root = tk.Tk()
    App(root)
    root.mainloop()

def demarrer():
    root = tk.Tk()
    Connexion(root)
    root.mainloop()

if __name__ == "__main__":
    demarrer()