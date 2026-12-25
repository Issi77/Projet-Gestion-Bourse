
import customtkinter as ctk
from tkinter import ttk, messagebox

from controllers.paiement_controller import PaiementController
from models.paiement import Paiement


class PaiementViews(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="#0F172A")

        self.controller = PaiementController()
        self.paiement_selectionne = None
        self.bourses = {}

        self.creer_interface()
        self.charger_bourses()
        self.afficher_paiements()

    # ================= INTERFACE =================

    def creer_interface(self):

        titre = ctk.CTkLabel(
            self,
            text="Gestion des paiements",
            font=("Arial", 27, "bold"),
            text_color="white"
        )
        titre.pack(anchor="w", padx=25, pady=(20, 3))

        description = ctk.CTkLabel(
            self,
            text="Enregistrement et suivi des versements de bourses",
            font=("Arial", 13),
            text_color="#94A3B8"
        )
        description.pack(anchor="w", padx=25, pady=(0, 15))

        # ================= STATISTIQUES =================

        stats = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        stats.pack(fill="x", padx=20, pady=5)

        self.card_nombre = self.creer_carte(
            stats,
            "Nombre de paiements",
            "0",
            "#3B82F6"
        )

        self.card_total = self.creer_carte(
            stats,
            "Montant total versé",
            "0 FCFA",
            "#22C55E"
        )

        self.card_bourses = self.creer_carte(
            stats,
            "Bourses payées",
            "0",
            "#F59E0B"
        )

        # ================= FORMULAIRE =================

        formulaire = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )
        formulaire.pack(fill="x", padx=25, pady=12)

        ctk.CTkLabel(
            formulaire,
            text="Informations du paiement",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=0,
            columnspan=4,
            padx=20,
            pady=15,
            sticky="w"
        )

        # Bourse

        ctk.CTkLabel(
            formulaire,
            text="Bourse concernée",
            text_color="#CBD5E1"
        ).grid(row=1, column=0, padx=15, sticky="w")

        self.combo_bourse = ctk.CTkComboBox(
            formulaire,
            values=["Aucune bourse"],
            width=250,
            height=38,
            state="readonly"
        )
        self.combo_bourse.grid(
            row=2,
            column=0,
            padx=15,
            pady=(5, 15)
        )

        # Mois

        ctk.CTkLabel(
            formulaire,
            text="Mois payé",
            text_color="#CBD5E1"
        ).grid(row=1, column=1, padx=15, sticky="w")

        self.entry_mois = ctk.CTkEntry(
            formulaire,
            placeholder_text="Ex: Décembre 2026",
            width=200,
            height=38
        )
        self.entry_mois.grid(
            row=2,
            column=1,
            padx=15,
            pady=(5, 15)
        )

        # Montant

        ctk.CTkLabel(
            formulaire,
            text="Montant payé (FCFA)",
            text_color="#CBD5E1"
        ).grid(row=1, column=2, padx=15, sticky="w")

        self.entry_montant = ctk.CTkEntry(
            formulaire,
            placeholder_text="Ex: 50000",
            width=200,
            height=38
        )
        self.entry_montant.grid(
            row=2,
            column=2,
            padx=15,
            pady=(5, 15)
        )

        # Date

        ctk.CTkLabel(
            formulaire,
            text="Date de paiement",
            text_color="#CBD5E1"
        ).grid(row=3, column=0, padx=15, sticky="w")

        self.entry_date = ctk.CTkEntry(
            formulaire,
            placeholder_text="AAAA-MM-JJ",
            width=250,
            height=38
        )
        self.entry_date.grid(
            row=4,
            column=0,
            padx=15,
            pady=(5, 15)
        )

        # Observation

        ctk.CTkLabel(
            formulaire,
            text="Observation",
            text_color="#CBD5E1"
        ).grid(row=3, column=1, padx=15, sticky="w")

        self.entry_observation = ctk.CTkEntry(
            formulaire,
            placeholder_text="Informations complémentaires",
            height=38
        )
        self.entry_observation.grid(
            row=4,
            column=1,
            columnspan=2,
            padx=15,
            pady=(5, 15),
            sticky="ew"
        )

        formulaire.grid_columnconfigure(3, weight=1)

        # ================= BOUTONS =================

        boutons = ctk.CTkFrame(
            formulaire,
            fg_color="transparent"
        )
        boutons.grid(
            row=5,
            column=0,
            columnspan=4,
            padx=15,
            pady=(5, 18),
            sticky="w"
        )

        ctk.CTkButton(
            boutons,
            text="Ajouter",
            width=110,
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.ajouter
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            boutons,
            text="Modifier",
            width=110,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.modifier
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            boutons,
            text="Supprimer",
            width=110,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.supprimer
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            boutons,
            text="Effacer",
            width=110,
            fg_color="#475569",
            hover_color="#334155",
            command=self.effacer
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            boutons,
            text="Actualiser",
            width=110,
            fg_color="#7C3AED",
            hover_color="#6D28D9",
            command=self.actualiser
        ).pack(side="left", padx=5)

        # ================= HISTORIQUE =================

        tableau_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )
        tableau_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 20)
        )

        entete_tableau = ctk.CTkFrame(
            tableau_frame,
            fg_color="transparent"
        )
        entete_tableau.pack(
            fill="x",
            padx=20,
            pady=12
        )

        ctk.CTkLabel(
            entete_tableau,
            text="Historique des paiements",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).pack(side="left")

        self.label_resultats = ctk.CTkLabel(
            entete_tableau,
            text="0 paiement",
            text_color="#94A3B8"
        )
        self.label_resultats.pack(side="right")

        # Style du tableau

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Paiements.Treeview",
            background="#0F172A",
            foreground="#E2E8F0",
            fieldbackground="#0F172A",
            rowheight=35,
            font=("Arial", 10)
        )

        style.configure(
            "Paiements.Treeview.Heading",
            background="#2563EB",
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=10
        )

        style.map(
            "Paiements.Treeview",
            background=[("selected", "#1D4ED8")],
            foreground=[("selected", "white")]
        )

        # Colonnes

        colonnes = (
            "id",
            "matricule",
            "nom",
            "prenom",
            "organisme",
            "mois",
            "montant",
            "date",
            "observation"
        )

        self.tableau = ttk.Treeview(
            tableau_frame,
            columns=colonnes,
            show="headings",
            style="Paiements.Treeview"
        )

        titres = {
            "id": "ID",
            "matricule": "Matricule",
            "nom": "Nom de l'étudiant",
            "prenom": "Prénom",
            "organisme": "Organisme",
            "mois": "Mois payé",
            "montant": "Montant (FCFA)",
            "date": "Date paiement",
            "observation": "Observation"
        }

        largeurs = {
            "id": 55,
            "matricule": 115,
            "nom": 180,
            "prenom": 180,
            "organisme": 180,
            "mois": 140,
            "montant": 150,
            "date": 130,
            "observation": 220
        }

        for colonne in colonnes:

            self.tableau.heading(
                colonne,
                text=titres[colonne]
            )

            self.tableau.column(
                colonne,
                width=largeurs[colonne],
                minwidth=largeurs[colonne],
                anchor="center",
                stretch=False
            )

        # Lignes alternées

        self.tableau.tag_configure(
            "pair",
            background="#172554",
            foreground="white"
        )

        self.tableau.tag_configure(
            "impair",
            background="#0F172A",
            foreground="white"
        )

        # Barres de défilement

        scroll_y = ttk.Scrollbar(
            tableau_frame,
            orient="vertical",
            command=self.tableau.yview
        )

        scroll_x = ttk.Scrollbar(
            tableau_frame,
            orient="horizontal",
            command=self.tableau.xview
        )

        self.tableau.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.tableau.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 0)
        )

        scroll_y.pack(
            side="right",
            fill="y",
            padx=(0, 5)
        )

        scroll_x.pack(
            fill="x",
            padx=10,
            pady=(0, 10)
        )

        self.tableau.bind(
            "<<TreeviewSelect>>",
            self.selectionner_paiement
        )

    # ================= CARTES STATISTIQUES =================

    def creer_carte(self, parent, titre, valeur, couleur):

        carte = ctk.CTkFrame(
            parent,
            fg_color="#1E293B",
            corner_radius=12
        )

        carte.pack(
            side="left",
            fill="x",
            expand=True,
            padx=7
        )

        ctk.CTkLabel(
            carte,
            text=titre,
            text_color="#94A3B8",
            font=("Arial", 13)
        ).pack(padx=15, pady=(15, 5))

        label = ctk.CTkLabel(
            carte,
            text=valeur,
            text_color=couleur,
            font=("Arial", 22, "bold")
        )

        label.pack(padx=15, pady=(5, 15))

        return label

    # ================= CHARGER LES BOURSES =================

    def charger_bourses(self):

        try:
            resultats = self.controller.recuperer_bourses()

            valeurs = []

            self.bourses.clear()

            for bourse in resultats:

                identifiant = bourse[0]

                affichage = (
                    f"{identifiant} - "
                    f"{bourse[1]} - "
                    f"{bourse[2]} {bourse[3]}"
                )

                self.bourses[affichage] = identifiant
                valeurs.append(affichage)

            if valeurs:

                self.combo_bourse.configure(values=valeurs)
                self.combo_bourse.set(valeurs[0])

            else:

                self.combo_bourse.configure(
                    values=["Aucune bourse"]
                )
                self.combo_bourse.set("Aucune bourse")

        except Exception as e:

            messagebox.showerror(
                "Erreur",
                f"Chargement des bourses impossible : {e}"
            )

    # ================= AJOUTER =================

    def ajouter(self):

        try:

            bourse = self.bourses.get(
                self.combo_bourse.get()
            )

            if bourse is None:
                messagebox.showwarning(
                    "Attention",
                    "Veuillez sélectionner une bourse."
                )
                return

            mois = self.entry_mois.get().strip()
            montant = float(self.entry_montant.get())
            date = self.entry_date.get().strip()
            observation = self.entry_observation.get().strip()

            if not mois or not date:
                messagebox.showwarning(
                    "Attention",
                    "Veuillez remplir les champs obligatoires."
                )
                return

            if montant <= 0:
                messagebox.showwarning(
                    "Attention",
                    "Le montant doit être supérieur à zéro."
                )
                return

            paiement = Paiement(
                bourse,
                mois,
                montant,
                date,
                observation
            )

            if self.controller.ajouter(paiement):

                messagebox.showinfo(
                    "Succès",
                    "Paiement enregistré avec succès !"
                )

                self.effacer()
                self.actualiser()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Paiement déjà enregistré ou données invalides."
                )

        except ValueError:

            messagebox.showerror(
                "Erreur",
                "Veuillez saisir un montant valide."
            )

    # ================= AFFICHER LES PAIEMENTS =================

    def afficher_paiements(self):

        for ligne in self.tableau.get_children():
            self.tableau.delete(ligne)

        paiements = self.controller.afficher_tous()

        for index, paiement in enumerate(paiements):

            valeurs = list(paiement)

            valeurs[6] = f"{float(valeurs[6]):,.0f}"

            tag = "pair" if index % 2 == 0 else "impair"

            self.tableau.insert(
                "",
                "end",
                values=valeurs,
                tags=(tag,)
            )

        self.label_resultats.configure(
            text=f"{len(paiements)} paiement(s)"
        )

    # ================= STATISTIQUES =================

    def afficher_statistiques(self):

        resultat = self.controller.statistiques()

        nombre = resultat[0]
        montant = resultat[1]
        bourses = resultat[2]

        self.card_nombre.configure(
            text=str(nombre)
        )

        self.card_total.configure(
            text=f"{montant:,.0f} FCFA"
        )

        self.card_bourses.configure(
            text=str(bourses)
        )

    # ================= SELECTIONNER =================

    def selectionner_paiement(self, event):

        selection = self.tableau.selection()

        if not selection:
            return

        valeurs = self.tableau.item(
            selection[0],
            "values"
        )

        self.paiement_selectionne = int(valeurs[0])

        # Récupérer la bourse

        bourse_id = self.controller.recuperer_bourse_id(
            self.paiement_selectionne
        )

        for affichage, identifiant in self.bourses.items():

            if identifiant == bourse_id:
                self.combo_bourse.set(affichage)
                break

        # Remplir les champs

        champs = [
            (self.entry_mois, valeurs[5]),
            (self.entry_montant, str(valeurs[6]).replace(",", "")),
            (self.entry_date, valeurs[7]),
            (self.entry_observation, valeurs[8])
        ]

        for champ, valeur in champs:

            champ.delete(0, "end")
            champ.insert(0, valeur)

    # ================= MODIFIER =================

    def modifier(self):

        if self.paiement_selectionne is None:

            messagebox.showwarning(
                "Attention",
                "Sélectionnez un paiement dans le tableau."
            )
            return

        try:

            bourse = self.bourses.get(
                self.combo_bourse.get()
            )

            if bourse is None:
                messagebox.showwarning(
                    "Attention",
                    "Veuillez sélectionner une bourse."
                )
                return

            mois = self.entry_mois.get().strip()
            montant = float(self.entry_montant.get())
            date = self.entry_date.get().strip()
            observation = self.entry_observation.get().strip()

            if not mois or not date or montant <= 0:
                messagebox.showwarning(
                    "Attention",
                    "Vérifiez les informations saisies."
                )
                return

            paiement = Paiement(
                bourse,
                mois,
                montant,
                date,
                observation
            )

            if self.controller.modifier(
                self.paiement_selectionne,
                paiement
            ):

                messagebox.showinfo(
                    "Succès",
                    "Paiement modifié avec succès !"
                )

                self.effacer()
                self.actualiser()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Modification impossible."
                )

        except ValueError:

            messagebox.showerror(
                "Erreur",
                "Le montant doit être un nombre valide."
            )

    # ================= SUPPRIMER =================

    def supprimer(self):

        if self.paiement_selectionne is None:

            messagebox.showwarning(
                "Attention",
                "Sélectionnez un paiement à supprimer."
            )
            return

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment supprimer ce paiement ?"
        )

        if confirmation:

            if self.controller.supprimer(
                self.paiement_selectionne
            ):

                messagebox.showinfo(
                    "Succès",
                    "Paiement supprimé avec succès !"
                )

                self.effacer()
                self.actualiser()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Suppression impossible."
                )

    # ================= EFFACER =================

    def effacer(self):

        self.paiement_selectionne = None

        self.combo_bourse.set("")

        for champ in (
            self.entry_mois,
            self.entry_montant,
            self.entry_date,
            self.entry_observation
        ):

            champ.delete(0, "end")

        self.tableau.selection_remove(
            self.tableau.selection()
        )

    # ================= ACTUALISER =================

    def actualiser(self):

        try:

            self.charger_bourses()
            self.afficher_paiements()
            self.afficher_statistiques()

        except Exception as e:

            messagebox.showerror(
                "Erreur",
                f"Actualisation impossible : {e}"
            )
