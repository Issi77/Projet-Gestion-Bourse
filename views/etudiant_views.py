
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox

from models.etudiant import Etudiant
from controllers.etudiant_controller import EtudiantController


class EtudiantViews(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="transparent",
            corner_radius=0
        )

        self.parent = parent
        self.controller = EtudiantController()
        self.identifiant_selectionne = None
        self.champs = {}

        self.creer_interface()
        self.afficher_etudiants()

    # ==================================
    # INTERFACE
    # ==================================

    def creer_interface(self):

        self.conteneur = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.conteneur.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # ENTETE

        entete = ctk.CTkFrame(
            self.conteneur,
            fg_color="transparent"
        )

        entete.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            entete,
            text="Gestion des étudiants",
            font=("Arial", 25, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Gérez les informations et les inscriptions des étudiants.",
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=5)

        # STATISTIQUE

        self.carte = ctk.CTkFrame(
            self.conteneur,
            fg_color="#172554",
            corner_radius=12,
            height=85
        )

        self.carte.pack(fill="x", pady=(0, 18))
        self.carte.pack_propagate(False)

        ctk.CTkLabel(
            self.carte,
            text="TOTAL DES ÉTUDIANTS",
            font=("Arial", 11, "bold"),
            text_color="#BFDBFE"
        ).pack(anchor="w", padx=20, pady=(12, 2))

        self.total_label = ctk.CTkLabel(
            self.carte,
            text="0",
            font=("Arial", 25, "bold"),
            text_color="#FFFFFF"
        )

        self.total_label.pack(anchor="w", padx=20)

        # FORMULAIRE

        formulaire = ctk.CTkFrame(
            self.conteneur,
            fg_color="#1E293B",
            corner_radius=12
        )

        formulaire.pack(fill="x", pady=(0, 18))

        ctk.CTkLabel(
            formulaire,
            text="Informations de l'étudiant",
            font=("Arial", 16, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w", padx=18, pady=15)

        champs_frame = ctk.CTkFrame(
            formulaire,
            fg_color="transparent"
        )

        champs_frame.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        noms = [
            "Matricule",
            "Nom",
            "Prénom",
            "Filière",
            "Niveau",
            "Moyenne",
            "Téléphone",
            "Email"
        ]

        for i, nom in enumerate(noms):

            ligne = i // 4
            colonne = i % 4

            champs_frame.grid_columnconfigure(
                colonne,
                weight=1
            )

            bloc = ctk.CTkFrame(
                champs_frame,
                fg_color="transparent"
            )

            bloc.grid(
                row=ligne,
                column=colonne,
                padx=6,
                pady=7,
                sticky="ew"
            )

            ctk.CTkLabel(
                bloc,
                text=nom,
                font=("Arial", 11, "bold"),
                text_color="#CBD5E1"
            ).pack(anchor="w", pady=(0, 5))

            champ = ctk.CTkEntry(
                bloc,
                height=35,
                corner_radius=7,
                fg_color="#0F172A",
                border_color="#334155",
                text_color="#FFFFFF",
                placeholder_text=f"Entrer {nom.lower()}"
            )

            champ.pack(fill="x")

            self.champs[nom] = champ

        # BOUTONS

        boutons = ctk.CTkFrame(
            formulaire,
            fg_color="transparent"
        )

        boutons.pack(
            fill="x",
            padx=18,
            pady=(0, 15)
        )

        ctk.CTkButton(
            boutons,
            text="+ Ajouter",
            width=120,
            height=36,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.ajouter_etudiant
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            boutons,
            text="Modifier",
            width=110,
            height=36,
            fg_color="#D97706",
            hover_color="#B45309",
            command=self.modifier_etudiant
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            boutons,
            text="Supprimer",
            width=110,
            height=36,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.supprimer_etudiant
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            boutons,
            text="Vider",
            width=90,
            height=36,
            fg_color="#475569",
            hover_color="#334155",
            command=self.vider_champs
        ).pack(side="left", padx=4)

        # RECHERCHE

        recherche_frame = ctk.CTkFrame(
            self.conteneur,
            fg_color="transparent"
        )

        recherche_frame.pack(
            fill="x",
            pady=(0, 12)
        )

        ctk.CTkLabel(
            recherche_frame,
            text="Liste des étudiants",
            font=("Arial", 17, "bold"),
            text_color="#F8FAFC"
        ).pack(side="left")

        self.recherche = ctk.CTkEntry(
            recherche_frame,
            width=230,
            height=35,
            placeholder_text="Rechercher un étudiant..."
        )

        self.recherche.pack(side="right", padx=5)

        ctk.CTkButton(
            recherche_frame,
            text="Rechercher",
            width=100,
            height=35,
            command=self.rechercher_etudiant
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            recherche_frame,
            text="Tout afficher",
            width=100,
            height=35,
            fg_color="#334155",
            hover_color="#475569",
            command=self.afficher_etudiants
        ).pack(side="right", padx=5)

        # TABLEAU

        tableau_frame = ctk.CTkFrame(
            self.conteneur,
            fg_color="#1E293B",
            corner_radius=10
        )

        tableau_frame.pack(
            fill="both",
            expand=True
        )

        colonnes = (
            "id",
            "matricule",
            "nom",
            "prenom",
            "filiere",
            "niveau",
            "moyenne",
            "mention",
            "telephone",
            "email"
        )

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1E293B",
            foreground="#E2E8F0",
            fieldbackground="#1E293B",
            rowheight=35,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#172554",
            foreground="white",
            font=("Arial", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")]
        )

        self.tableau = ttk.Treeview(
            tableau_frame,
            columns=colonnes,
            show="headings"
        )

        entetes = {
            "id": "ID",
            "matricule": "Matricule",
            "nom": "Nom",
            "prenom": "Prénom",
            "filiere": "Filière",
            "niveau": "Niveau",
            "moyenne": "Moyenne",
            "mention": "Mention",
            "telephone": "Téléphone",
            "email": "Email"
        }

        largeurs = {
            "id": 45,
            "matricule": 110,
            "nom": 110,
            "prenom": 110,
            "filiere": 110,
            "niveau": 75,
            "moyenne": 75,
            "mention": 90,
            "telephone": 115,
            "email": 190
        }

        for colonne in colonnes:

            self.tableau.heading(
                colonne,
                text=entetes[colonne]
            )

            self.tableau.column(
                colonne,
                width=largeurs[colonne],
                minwidth=45,
                anchor="center"
            )

        scrollbar_y = ttk.Scrollbar(
            tableau_frame,
            orient="vertical",
            command=self.tableau.yview
        )

        scrollbar_x = ttk.Scrollbar(
            tableau_frame,
            orient="horizontal",
            command=self.tableau.xview
        )

        self.tableau.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.tableau.pack(
            side="top",
            fill="both",
            expand=True,
            padx=8,
            pady=(8, 0)
        )

        scrollbar_y.pack(
            side="right",
            fill="y",
            pady=(8, 0)
        )

        scrollbar_x.pack(
            side="bottom",
            fill="x",
            padx=8,
            pady=8
        )

        self.tableau.bind(
            "<<TreeviewSelect>>",
            self.selectionner_etudiant
        )

    # ==================================
    # AFFICHER LES ETUDIANTS
    # ==================================

    def afficher_etudiants(self):

        try:

            for ligne in self.tableau.get_children():
                self.tableau.delete(ligne)

            etudiants = self.controller.afficher()

            for etudiant in etudiants:

                self.tableau.insert(
                    "",
                    "end",
                    values=etudiant
                )

            self.total_label.configure(
                text=str(len(etudiants))
            )

        except Exception as erreur:

            messagebox.showerror(
                "Erreur",
                f"Impossible de charger les étudiants :\n{erreur}"
            )

    # ==================================
    # SELECTIONNER
    # ==================================

    def selectionner_etudiant(self, event=None):

        selection = self.tableau.selection()

        if not selection:
            return

        valeurs = self.tableau.item(
            selection[0],
            "values"
        )

        if len(valeurs) < 10:
            return

        self.identifiant_selectionne = valeurs[0]

        champs = {
            "Matricule": valeurs[1],
            "Nom": valeurs[2],
            "Prénom": valeurs[3],
            "Filière": valeurs[4],
            "Niveau": valeurs[5],
            "Moyenne": valeurs[6],
            "Téléphone": valeurs[8],
            "Email": valeurs[9]
        }

        for nom, valeur in champs.items():

            self.champs[nom].delete(0, tk.END)
            self.champs[nom].insert(0, valeur)

    # ==================================
    # RECUPERER LES DONNEES
    # ==================================

    def recuperer_donnees(self):

        donnees = {}

        for nom, champ in self.champs.items():

            valeur = champ.get().strip()

            if not valeur:

                raise ValueError(
                    f"Le champ {nom} est obligatoire."
                )

            donnees[nom] = valeur

        try:

            moyenne = float(donnees["Moyenne"].replace(",", "."))

        except ValueError:

            raise ValueError(
                "La moyenne doit être un nombre valide."
            )

        if not 0 <= moyenne <= 20:

            raise ValueError(
                "La moyenne doit être comprise entre 0 et 20."
            )

        donnees["Moyenne"] = moyenne

        return donnees

    # ==================================
    # CREER UN ETUDIANT
    # ==================================

    def creer_objet_etudiant(self):

        donnees = self.recuperer_donnees()

        return Etudiant(
            donnees["Matricule"],
            donnees["Nom"],
            donnees["Prénom"],
            donnees["Filière"],
            donnees["Niveau"],
            donnees["Moyenne"],
            donnees["Téléphone"],
            donnees["Email"]
        )

    # ==================================
    # AJOUTER
    # ==================================

    def ajouter_etudiant(self):

        try:

            etudiant = self.creer_objet_etudiant()

            resultat = self.controller.ajouter(etudiant)

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Étudiant ajouté avec succès."
                )

                self.vider_champs()
                self.afficher_etudiants()

            else:

                messagebox.showwarning(
                    "Attention",
                    "L'étudiant n'a pas pu être ajouté."
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

        except Exception as erreur:

            messagebox.showerror(
                "Erreur d'ajout",
                str(erreur)
            )

    # ==================================
    # MODIFIER
    # ==================================

    def modifier_etudiant(self):

        if self.identifiant_selectionne is None:

            messagebox.showwarning(
                "Attention",
                "Veuillez sélectionner un étudiant."
            )

            return

        try:

            etudiant = self.creer_objet_etudiant()

            resultat = self.controller.modifier(
                self.identifiant_selectionne,
                etudiant
            )

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Étudiant modifié avec succès."
                )

                self.vider_champs()
                self.afficher_etudiants()

            else:

                messagebox.showwarning(
                    "Attention",
                    "Modification impossible."
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

        except Exception as erreur:

            messagebox.showerror(
                "Erreur de modification",
                str(erreur)
            )

    # ==================================
    # SUPPRIMER
    # ==================================

    def supprimer_etudiant(self):

        if self.identifiant_selectionne is None:

            messagebox.showwarning(
                "Attention",
                "Veuillez sélectionner un étudiant."
            )

            return

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment supprimer cet étudiant ?"
        )

        if not confirmation:
            return

        try:

            resultat = self.controller.supprimer(
                self.identifiant_selectionne
            )

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Étudiant supprimé avec succès."
                )

                self.vider_champs()
                self.afficher_etudiants()

            else:

                messagebox.showwarning(
                    "Attention",
                    "Suppression impossible."
                )

        except Exception as erreur:

            messagebox.showerror(
                "Erreur de suppression",
                str(erreur)
            )

    # ==================================
    # RECHERCHER
    # ==================================

    def rechercher_etudiant(self):

        try:

            mot_cle = self.recherche.get().strip()

            resultats = self.controller.rechercher(mot_cle)

            for ligne in self.tableau.get_children():
                self.tableau.delete(ligne)

            for etudiant in resultats:

                self.tableau.insert(
                    "",
                    "end",
                    values=etudiant
                )

            self.total_label.configure(
                text=str(len(resultats))
            )

            self.identifiant_selectionne = None

        except Exception as erreur:

            messagebox.showerror(
                "Erreur de recherche",
                str(erreur)
            )

    # ==================================
    # VIDER LES CHAMPS
    # ==================================

    def vider_champs(self):

        for champ in self.champs.values():

            champ.delete(0, tk.END)

        self.identifiant_selectionne = None

        for selection in self.tableau.selection():

            self.tableau.selection_remove(selection)
