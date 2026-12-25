
import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import date

from controllers.dossier_controller import DossierController


class DossierViews(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = DossierController()
        self.dossiers = []

        self.creer_interface()
        self.afficher_dossiers()

    # =====================================
    # INTERFACE PRINCIPALE
    # =====================================

    def creer_interface(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        # TITRE
        entete = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        entete.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=30,
            pady=(25, 10)
        )

        ctk.CTkLabel(
            entete,
            text="Gestion des dossiers",
            font=("Arial", 27, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Enregistrement, validation et suivi des demandes de bourses",
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=5)

        # =====================================
        # STATISTIQUES
        # =====================================

        statistiques = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        statistiques.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=30,
            pady=10
        )

        statistiques.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        self.total_label = self.creer_carte(
            statistiques, 0,
            "Total des dossiers", "0", "#2563EB"
        )

        self.attente_label = self.creer_carte(
            statistiques, 1,
            "En attente", "0", "#D97706"
        )

        self.valide_label = self.creer_carte(
            statistiques, 2,
            "Dossiers validés", "0", "#059669"
        )

        self.rejete_label = self.creer_carte(
            statistiques, 3,
            "Dossiers rejetés", "0", "#DC2626"
        )

        # =====================================
        # FORMULAIRE
        # =====================================

        formulaire = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )

        formulaire.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=30,
            pady=10
        )

        ctk.CTkLabel(
            formulaire,
            text="＋ Nouveau dossier",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=20, pady=(15, 10))

        champs = ctk.CTkFrame(
            formulaire,
            fg_color="transparent"
        )

        champs.pack(fill="x", padx=15)

        champs.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.etudiant = self.creer_champ(
            champs, 0, "ID de l'étudiant"
        )

        self.organisme = self.creer_champ(
            champs, 1, "ID de l'organisme"
        )

        self.observation = self.creer_champ(
            champs, 2, "Observation facultative"
        )

        ctk.CTkButton(
            formulaire,
            text="＋ Ajouter le dossier",
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 12, "bold"),
            command=self.ajouter_dossier
        ).pack(
            anchor="e",
            padx=20,
            pady=15
        )

        # =====================================
        # LISTE DES DOSSIERS
        # =====================================

        liste = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )

        liste.grid(
            row=4,
            column=0,
            sticky="nsew",
            padx=30,
            pady=(10, 25)
        )

        liste.grid_columnconfigure(0, weight=1)
        liste.grid_rowconfigure(2, weight=1)

        # TITRE ET RECHERCHE

        haut = ctk.CTkFrame(
            liste,
            fg_color="transparent"
        )

        haut.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=20,
            pady=15
        )

        haut.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            haut,
            text="Liste des dossiers",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).grid(row=0, column=0, sticky="w")

        self.recherche = ctk.CTkEntry(
            haut,
            width=220,
            height=35,
            placeholder_text="Rechercher un dossier...",
            fg_color="#0F172A",
            border_color="#334155",
            text_color="white"
        )

        self.recherche.grid(
            row=0,
            column=1,
            padx=8
        )

        self.recherche.bind(
            "<KeyRelease>",
            self.rechercher_dossier
        )

        ctk.CTkButton(
            haut,
            text="Actualiser",
            width=90,
            height=35,
            fg_color="#334155",
            hover_color="#475569",
            command=self.afficher_dossiers
        ).grid(row=0, column=2, padx=5)

        # =====================================
        # STYLE DU TABLEAU
        # =====================================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#0F172A",
            foreground="#E2E8F0",
            fieldbackground="#0F172A",
            rowheight=35,
            borderwidth=0,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=8
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

        # TABLEAU ET SCROLLBAR

        tableau_frame = ctk.CTkFrame(
            liste,
            fg_color="#0F172A",
            corner_radius=8
        )

        tableau_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=20,
            pady=5
        )

        tableau_frame.grid_columnconfigure(0, weight=1)
        tableau_frame.grid_rowconfigure(0, weight=1)

        colonnes = (
            "ID",
            "Matricule",
            "Nom",
            "Prénom",
            "Organisme",
            "Date",
            "Statut"
        )

        self.tableau = ttk.Treeview(
            tableau_frame,
            columns=colonnes,
            show="headings",
            selectmode="browse"
        )

        largeurs = {
            "ID": 55,
            "Matricule": 110,
            "Nom": 120,
            "Prénom": 120,
            "Organisme": 140,
            "Date": 110,
            "Statut": 110
        }

        for colonne in colonnes:

            self.tableau.heading(
                colonne,
                text=colonne
            )

            self.tableau.column(
                colonne,
                width=largeurs[colonne],
                anchor="center"
            )

        self.tableau.tag_configure(
            "valide",
            foreground="#34D399"
        )

        self.tableau.tag_configure(
            "rejete",
            foreground="#F87171"
        )

        self.tableau.tag_configure(
            "attente",
            foreground="#FBBF24"
        )

        self.tableau.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar = ttk.Scrollbar(
            tableau_frame,
            orient="vertical",
            command=self.tableau.yview
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.tableau.configure(
            yscrollcommand=scrollbar.set
        )

        # =====================================
        # BOUTONS D'ACTION
        # =====================================

        commandes = ctk.CTkFrame(
            liste,
            fg_color="transparent"
        )

        commandes.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=20,
            pady=15
        )

        ctk.CTkButton(
            commandes,
            text="✓ Valider",
            width=120,
            height=36,
            fg_color="#059669",
            hover_color="#047857",
            command=lambda: self.modifier_statut("Validé")
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            commandes,
            text="✕ Rejeter",
            width=120,
            height=36,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=lambda: self.modifier_statut("Rejeté")
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            commandes,
            text="Supprimer",
            width=120,
            height=36,
            fg_color="#475569",
            hover_color="#334155",
            command=self.supprimer_dossier
        ).pack(side="right", padx=5)

    # =====================================
    # CREATION DES CARTES
    # =====================================

    def creer_carte(self, parent, colonne, titre, valeur, couleur):

        carte = ctk.CTkFrame(
            parent,
            fg_color="#1E293B",
            corner_radius=12,
            height=105
        )

        carte.grid(
            row=0,
            column=colonne,
            sticky="ew",
            padx=6
        )

        carte.pack_propagate(False)

        ctk.CTkFrame(
            carte,
            fg_color=couleur,
            width=5,
            corner_radius=5
        ).pack(side="left", fill="y", padx=(0, 12))

        contenu = ctk.CTkFrame(
            carte,
            fg_color="transparent"
        )

        contenu.pack(
            side="left",
            expand=True,
            fill="both",
            pady=15
        )

        ctk.CTkLabel(
            contenu,
            text=titre,
            font=("Arial", 11),
            text_color="#94A3B8"
        ).pack(anchor="w")

        label = ctk.CTkLabel(
            contenu,
            text=valeur,
            font=("Arial", 25, "bold"),
            text_color="white"
        )

        label.pack(anchor="w", pady=5)

        return label

    # =====================================
    # CREATION DES CHAMPS
    # =====================================

    def creer_champ(self, parent, colonne, placeholder):

        champ = ctk.CTkEntry(
            parent,
            height=38,
            placeholder_text=placeholder,
            fg_color="#0F172A",
            border_color="#334155",
            text_color="white",
            corner_radius=8
        )

        champ.grid(
            row=0,
            column=colonne,
            sticky="ew",
            padx=5,
            pady=5
        )

        return champ

    # =====================================
    # AJOUTER UN DOSSIER
    # =====================================

    def ajouter_dossier(self):

        try:

            etudiant_id = int(self.etudiant.get())
            organisme_id = int(self.organisme.get())

            if etudiant_id <= 0 or organisme_id <= 0:
                raise ValueError

            observation = self.observation.get().strip()

            resultat = self.controller.ajouter(
                etudiant_id,
                organisme_id,
                date.today().isoformat(),
                observation
            )

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Dossier ajouté avec succès."
                )

                self.etudiant.delete(0, "end")
                self.organisme.delete(0, "end")
                self.observation.delete(0, "end")

                self.afficher_dossiers()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Impossible d'ajouter le dossier."
                )

        except ValueError:

            messagebox.showwarning(
                "Attention",
                "Entre des identifiants numériques valides."
            )

    # =====================================
    # AFFICHER LES DOSSIERS
    # =====================================

    def afficher_dossiers(self):

        for element in self.tableau.get_children():
            self.tableau.delete(element)

        self.dossiers = self.controller.afficher_tous()

        self.actualiser_statistiques()

        self.rechercher_dossier()

    # =====================================
    # STATISTIQUES
    # =====================================

    def actualiser_statistiques(self):

        total = len(self.dossiers)
        valides = 0
        rejetes = 0
        attente = 0

        for dossier in self.dossiers:

            statut = str(dossier[6]).strip().lower()

            if statut in ("validé", "valide"):
                valides += 1

            elif statut in ("rejeté", "rejete"):
                rejetes += 1

            else:
                attente += 1

        self.total_label.configure(text=str(total))
        self.valide_label.configure(text=str(valides))
        self.rejete_label.configure(text=str(rejetes))
        self.attente_label.configure(text=str(attente))

    # =====================================
    # RECHERCHE
    # =====================================

    def rechercher_dossier(self, event=None):

        recherche = self.recherche.get().lower().strip()

        for element in self.tableau.get_children():
            self.tableau.delete(element)

        for dossier in self.dossiers:

            valeurs = dossier[:7]

            texte = " ".join(
                str(valeur).lower()
                for valeur in valeurs
            )

            if recherche in texte:

                statut = str(dossier[6]).lower()

                if statut in ("validé", "valide"):
                    tag = "valide"

                elif statut in ("rejeté", "rejete"):
                    tag = "rejete"

                else:
                    tag = "attente"

                self.tableau.insert(
                    "",
                    "end",
                    values=valeurs,
                    tags=(tag,)
                )

    # =====================================
    # MODIFIER LE STATUT
    # =====================================

    def modifier_statut(self, statut):

        selection = self.tableau.selection()

        if not selection:

            messagebox.showwarning(
                "Attention",
                "Sélectionne un dossier."
            )
            return

        valeurs = self.tableau.item(
            selection[0],
            "values"
        )

        dossier_id = valeurs[0]

        resultat = self.controller.modifier_statut(
            dossier_id,
            statut
        )

        if resultat:

            messagebox.showinfo(
                "Succès",
                f"Dossier {statut.lower()} avec succès."
            )

            self.afficher_dossiers()

        else:

            messagebox.showerror(
                "Erreur",
                "Impossible de modifier le statut."
            )

    # =====================================
    # SUPPRIMER UN DOSSIER
    # =====================================

    def supprimer_dossier(self):

        selection = self.tableau.selection()

        if not selection:

            messagebox.showwarning(
                "Attention",
                "Sélectionne un dossier."
            )
            return

        valeurs = self.tableau.item(
            selection[0],
            "values"
        )

        dossier_id = valeurs[0]

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment supprimer ce dossier ?"
        )

        if confirmation:

            resultat = self.controller.supprimer(dossier_id)

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Dossier supprimé avec succès."
                )

                self.afficher_dossiers()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Impossible de supprimer ce dossier."
                )
