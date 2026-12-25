
import customtkinter as ctk
from tkinter import ttk, messagebox

from controllers.organisme_controller import OrganismeController


class OrganismeViews(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = OrganismeController()
        self.organisme_id = None
        self.mode_modification = False

        self.creer_interface()
        self.afficher_tous()

    # ==================================
    # INTERFACE PRINCIPALE
    # ==================================

    def creer_interface(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        # ENTETE
        entete = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        entete.grid(
            row=0,
            column=0,
            padx=30,
            pady=(25, 10),
            sticky="ew"
        )

        ctk.CTkLabel(
            entete,
            text="Gestion des organismes",
            font=("Arial", 28, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Administration des organismes financeurs et partenaires",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(5, 0))

        self.creer_statistiques()
        self.creer_formulaire()
        self.creer_tableau()

    # ==================================
    # STATISTIQUES
    # ==================================

    def creer_statistiques(self):

        cadre = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        cadre.grid(
            row=1,
            column=0,
            padx=24,
            pady=10,
            sticky="ew"
        )

        cadre.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.statistiques = {}

        donnees = [
            ("Total des organismes", "total", "#3B82F6"),
            ("Seuil moyen", "seuil", "#22C55E"),
            ("Partenaires enregistrés", "partenaires", "#A78BFA")
        ]

        for i, (titre, cle, couleur) in enumerate(donnees):

            carte = ctk.CTkFrame(
                cadre,
                fg_color="#1E293B",
                corner_radius=12,
                border_width=1,
                border_color="#334155",
                height=95
            )

            carte.grid(
                row=0,
                column=i,
                padx=8,
                pady=5,
                sticky="ew"
            )

            carte.pack_propagate(False)

            ctk.CTkLabel(
                carte,
                text=titre,
                font=("Arial", 12, "bold"),
                text_color="#94A3B8"
            ).pack(
                anchor="w",
                padx=18,
                pady=(15, 5)
            )

            valeur = ctk.CTkLabel(
                carte,
                text="0",
                font=("Arial", 22, "bold"),
                text_color=couleur
            )

            valeur.pack(
                anchor="w",
                padx=18
            )

            self.statistiques[cle] = valeur

    # ==================================
    # FORMULAIRE
    # ==================================

    def creer_formulaire(self):

        self.formulaire = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155"
        )

        self.formulaire.grid(
            row=2,
            column=0,
            padx=30,
            pady=12,
            sticky="ew"
        )

        self.formulaire.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        # TITRE
        entete = ctk.CTkFrame(
            self.formulaire,
            fg_color="transparent"
        )

        entete.grid(
            row=0,
            column=0,
            columnspan=3,
            padx=22,
            pady=(18, 10),
            sticky="ew"
        )

        self.titre_formulaire = ctk.CTkLabel(
            entete,
            text="＋ Nouvel organisme",
            font=("Arial", 18, "bold"),
            text_color="white"
        )

        self.titre_formulaire.pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Complète les informations de l'organisme financeur",
            font=("Arial", 11),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(5, 0))

        # CHAMPS
        self.champs = {}

        champs = [
            ("Nom de l'organisme", "nom"),
            ("Adresse", "adresse"),
            ("Téléphone", "telephone"),
            ("Adresse email", "email"),
            ("Seuil de moyenne / 20", "seuil_moyenne")
        ]

        for i, (label, cle) in enumerate(champs):

            ligne = i // 3
            colonne = i % 3

            bloc = ctk.CTkFrame(
                self.formulaire,
                fg_color="transparent"
            )

            bloc.grid(
                row=ligne + 1,
                column=colonne,
                padx=16,
                pady=10,
                sticky="ew"
            )

            ctk.CTkLabel(
                bloc,
                text=label,
                font=("Arial", 11, "bold"),
                text_color="#CBD5E1"
            ).pack(
                anchor="w",
                pady=(0, 7)
            )

            entree = ctk.CTkEntry(
                bloc,
                height=40,
                corner_radius=8,
                placeholder_text=label,
                fg_color="#0F172A",
                border_color="#334155",
                text_color="white"
            )

            entree.pack(fill="x")

            self.champs[cle] = entree

        # ACTIONS
        commandes = ctk.CTkFrame(
            self.formulaire,
            fg_color="transparent"
        )

        commandes.grid(
            row=3,
            column=0,
            columnspan=3,
            padx=16,
            pady=(12, 8),
            sticky="ew"
        )

        self.bouton_ajouter = ctk.CTkButton(
            commandes,
            text="＋ Ajouter",
            width=125,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.ajouter
        )

        self.bouton_ajouter.pack(side="left", padx=5)

        self.bouton_modifier = ctk.CTkButton(
            commandes,
            text="Modifier",
            width=125,
            height=38,
            corner_radius=8,
            fg_color="#D97706",
            hover_color="#B45309",
            command=self.modifier
        )

        self.bouton_modifier.pack(side="left", padx=5)

        ctk.CTkButton(
            commandes,
            text="Vider",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#475569",
            hover_color="#334155",
            command=self.vider
        ).pack(side="left", padx=5)

        # MESSAGE
        self.message = ctk.CTkLabel(
            commandes,
            text="",
            font=("Arial", 11),
            text_color="#22C55E"
        )

        self.message.pack(
            side="left",
            padx=15
        )

    # ==================================
    # TABLEAU
    # ==================================

    def creer_tableau(self):

        self.tableau = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155"
        )

        self.tableau.grid(
            row=3,
            column=0,
            padx=30,
            pady=(10, 25),
            sticky="nsew"
        )

        self.tableau.grid_columnconfigure(0, weight=1)
        self.tableau.grid_rowconfigure(1, weight=1)

        # ENTETE DU TABLEAU
        haut = ctk.CTkFrame(
            self.tableau,
            fg_color="transparent"
        )

        haut.grid(
            row=0,
            column=0,
            padx=20,
            pady=15,
            sticky="ew"
        )

        haut.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            haut,
            text="Liste des organismes",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkButton(
            haut,
            text="↻ Actualiser",
            width=110,
            height=34,
            fg_color="#334155",
            hover_color="#475569",
            command=self.afficher_tous
        ).grid(
            row=0,
            column=1
        )

        # STYLE
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Organisme.Treeview",
            background="#0F172A",
            foreground="#E2E8F0",
            fieldbackground="#0F172A",
            rowheight=38,
            borderwidth=0,
            font=("Arial", 10)
        )

        style.configure(
            "Organisme.Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=10,
            relief="flat"
        )

        style.map(
            "Organisme.Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

        # ZONE TABLEAU
        zone = ctk.CTkFrame(
            self.tableau,
            fg_color="#0F172A",
            corner_radius=9
        )

        zone.grid(
            row=1,
            column=0,
            padx=18,
            pady=8,
            sticky="nsew"
        )

        zone.grid_columnconfigure(0, weight=1)
        zone.grid_rowconfigure(0, weight=1)

        colonnes = (
            "id",
            "nom",
            "adresse",
            "telephone",
            "email",
            "seuil"
        )

        self.liste = ttk.Treeview(
            zone,
            columns=colonnes,
            show="headings",
            style="Organisme.Treeview",
            selectmode="browse"
        )

        titres = {
            "id": "ID",
            "nom": "Organisme",
            "adresse": "Adresse",
            "telephone": "Téléphone",
            "email": "Email",
            "seuil": "Seuil / 20"
        }

        largeurs = {
            "id": 55,
            "nom": 180,
            "adresse": 180,
            "telephone": 130,
            "email": 200,
            "seuil": 100
        }

        for colonne in colonnes:

            self.liste.heading(
                colonne,
                text=titres[colonne]
            )

            self.liste.column(
                colonne,
                width=largeurs[colonne],
                minwidth=largeurs[colonne],
                anchor="center",
                stretch=True
            )

        scrollbar_y = ttk.Scrollbar(
            zone,
            orient="vertical",
            command=self.liste.yview
        )

        scrollbar_x = ttk.Scrollbar(
            zone,
            orient="horizontal",
            command=self.liste.xview
        )

        self.liste.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.liste.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar_y.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        scrollbar_x.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.liste.tag_configure(
            "pair",
            background="#172338"
        )

        self.liste.tag_configure(
            "impair",
            background="#1E293B"
        )

        self.liste.bind(
            "<<TreeviewSelect>>",
            self.selectionner
        )

        # ACTIONS
        actions = ctk.CTkFrame(
            self.tableau,
            fg_color="transparent"
        )

        actions.grid(
            row=2,
            column=0,
            padx=18,
            pady=15,
            sticky="ew"
        )

        ctk.CTkLabel(
            actions,
            text="Sélectionne une ligne pour modifier ou supprimer un organisme.",
            font=("Arial", 11),
            text_color="#94A3B8"
        ).pack(side="left")

        ctk.CTkButton(
            actions,
            text="Supprimer l'organisme",
            width=165,
            height=36,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.supprimer
        ).pack(side="right", padx=5)

    # ==================================
    # CHARGER LES ORGANISMES
    # ==================================

    def afficher_tous(self):

        for element in self.liste.get_children():
            self.liste.delete(element)

        organismes = self.controller.afficher_tous()

        for i, organisme in enumerate(organismes):

            valeurs = (
                organisme[0],
                organisme[1],
                organisme[2] or "-",
                organisme[3] or "-",
                organisme[4] or "-",
                organisme[5]
            )

            tag = "pair" if i % 2 == 0 else "impair"

            self.liste.insert(
                "",
                "end",
                values=valeurs,
                tags=(tag,)
            )

        self.actualiser_statistiques()

    # ==================================
    # STATISTIQUES
    # ==================================

    def actualiser_statistiques(self):

        organismes = self.controller.afficher_tous()

        total = len(organismes)

        if total:
            seuil_moyen = sum(
                float(o[5] or 0) for o in organismes
            ) / total
        else:
            seuil_moyen = 0

        self.statistiques["total"].configure(
            text=str(total)
        )

        self.statistiques["seuil"].configure(
            text=f"{seuil_moyen:.2f} / 20"
        )

        self.statistiques["partenaires"].configure(
            text=str(total)
        )

    # ==================================
    # SELECTIONNER UN ORGANISME
    # ==================================

    def selectionner(self, event):

        selection = self.liste.selection()

        if not selection:
            return

        valeurs = self.liste.item(
            selection[0],
            "values"
        )

        self.organisme_id = int(valeurs[0])

        for cle, valeur in zip(
            ["nom", "adresse", "telephone", "email", "seuil_moyenne"],
            valeurs[1:]
        ):

            self.champs[cle].delete(0, "end")
            self.champs[cle].insert(0, str(valeur))

        self.mode_modification = True

        self.titre_formulaire.configure(
            text="✎ Modification de l'organisme"
        )

        self.message.configure(
            text=f"Organisme sélectionné : {valeurs[1]}",
            text_color="#60A5FA"
        )

    # ==================================
    # VALIDATION
    # ==================================

    def valider_donnees(self):

        nom = self.champs["nom"].get().strip()
        adresse = self.champs["adresse"].get().strip()
        telephone = self.champs["telephone"].get().strip()
        email = self.champs["email"].get().strip()
        seuil = self.champs["seuil_moyenne"].get().strip()

        if not nom or not seuil:
            raise ValueError(
                "Le nom et le seuil de moyenne sont obligatoires."
            )

        try:
            seuil = float(seuil.replace(",", "."))
        except ValueError:
            raise ValueError(
                "Le seuil doit être un nombre valide."
            )

        if seuil < 0 or seuil > 20:
            raise ValueError(
                "Le seuil doit être compris entre 0 et 20."
            )

        if email and ("@" not in email or "." not in email):
            raise ValueError(
                "L'adresse email n'est pas valide."
            )

        return nom, adresse, telephone, email, seuil

    # ==================================
    # AJOUTER
    # ==================================

    def ajouter(self):

        try:

            donnees = self.valider_donnees()

            resultat = self.controller.ajouter(*donnees)

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Organisme ajouté avec succès !"
                )

                self.vider()
                self.afficher_tous()

            else:

                self.message.configure(
                    text="Impossible d'ajouter cet organisme.",
                    text_color="#EF4444"
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

    # ==================================
    # MODIFIER
    # ==================================

    def modifier(self):

        if self.organisme_id is None:

            messagebox.showwarning(
                "Attention",
                "Sélectionne un organisme dans le tableau."
            )
            return

        try:

            donnees = self.valider_donnees()

            resultat = self.controller.modifier(
                self.organisme_id,
                *donnees
            )

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Organisme modifié avec succès !"
                )

                self.vider()
                self.afficher_tous()

            else:

                self.message.configure(
                    text="Modification impossible.",
                    text_color="#EF4444"
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

    # ==================================
    # SUPPRIMER
    # ==================================

    def supprimer(self):

        if self.organisme_id is None:

            messagebox.showwarning(
                "Attention",
                "Sélectionne un organisme."
            )
            return

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Veux-tu vraiment supprimer cet organisme ?"
        )

        if not confirmation:
            return

        resultat = self.controller.supprimer(
            self.organisme_id
        )

        if resultat:

            messagebox.showinfo(
                "Succès",
                "Organisme supprimé avec succès."
            )

            self.vider()
            self.afficher_tous()

        else:

            messagebox.showerror(
                "Erreur",
                "Suppression impossible. Vérifie si cet organisme est utilisé."
            )

    # ==================================
    # VIDER
    # ==================================

    def vider(self):

        for entree in self.champs.values():
            entree.delete(0, "end")

        self.organisme_id = None
        self.mode_modification = False

        self.titre_formulaire.configure(
            text="＋ Nouvel organisme"
        )

        self.message.configure(text="")

        for element in self.liste.selection():
            self.liste.selection_remove(element)
