
import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime

from controllers.bourse_controller import BourseController
from models.bourse import Bourse


class BourseView(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = BourseController()
        self.bourse_selectionnee = None

        self.etudiants = {}
        self.organismes = {}

        self.creer_interface()
        self.charger_choix()
        self.charger_bourses()

    # ==================================
    # INTERFACE PRINCIPALE
    # ==================================

    def creer_interface(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # ENTETE
        entete = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        entete.grid(
            row=0,
            column=0,
            padx=30,
            pady=(25, 15),
            sticky="ew"
        )

        ctk.CTkLabel(
            entete,
            text="Gestion des bourses",
            font=("Arial", 28, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Attribution, suivi et gestion des bourses des étudiants",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(7, 0))

        self.creer_statistiques()

        # CONTENU PRINCIPAL
        contenu = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        contenu.grid(
            row=2,
            column=0,
            padx=30,
            pady=(15, 25),
            sticky="nsew"
        )

        contenu.grid_columnconfigure(
            0, weight=3, uniform="zones"
        )

        contenu.grid_columnconfigure(
            1, weight=2, uniform="zones"
        )

        contenu.grid_rowconfigure(0, weight=1)

        self.creer_tableau(contenu)
        self.creer_formulaire(contenu)

    # ==================================
    # CARTES STATISTIQUES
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

        for i in range(5):
            cadre.grid_columnconfigure(i, weight=1)

        self.cartes = {}

        donnees = [
            ("TOTAL DES BOURSES", "total", "#3B82F6", "▤"),
            ("BOURSES ACTIVES", "actives", "#22C55E", "✓"),
            ("SUSPENDUES", "suspendues", "#EF4444", "Ⅱ"),
            ("TERMINÉES", "terminees", "#F59E0B", "◷"),
            ("MONTANT MENSUEL", "montant", "#A78BFA", "₣")
        ]

        for i, (titre, cle, couleur, symbole) in enumerate(donnees):

            carte = ctk.CTkFrame(
                cadre,
                fg_color="#1E293B",
                corner_radius=14,
                border_width=1,
                border_color="#334155",
                height=115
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
                text=symbole,
                font=("Arial", 21, "bold"),
                text_color=couleur
            ).pack(anchor="w", padx=16, pady=(12, 0))

            ctk.CTkLabel(
                carte,
                text=titre,
                font=("Arial", 10, "bold"),
                text_color="#94A3B8"
            ).pack(anchor="w", padx=16, pady=(5, 0))

            valeur = ctk.CTkLabel(
                carte,
                text="0",
                font=("Arial", 19, "bold"),
                text_color="white"
            )

            valeur.pack(anchor="w", padx=16, pady=(3, 10))

            self.cartes[cle] = valeur

    # ==================================
    # TABLEAU DES BOURSES
    # ==================================

    def creer_tableau(self, parent):

        cadre = ctk.CTkFrame(
            parent,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155"
        )

        cadre.grid(
            row=0,
            column=0,
            padx=(0, 12),
            pady=5,
            sticky="nsew"
        )

        cadre.grid_columnconfigure(0, weight=1)
        cadre.grid_rowconfigure(1, weight=1)

        # ENTETE DU TABLEAU
        entete = ctk.CTkFrame(
            cadre,
            fg_color="transparent"
        )

        entete.grid(
            row=0,
            column=0,
            padx=20,
            pady=18,
            sticky="ew"
        )

        entete.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            entete,
            text="Liste des bourses",
            font=("Arial", 19, "bold"),
            text_color="white"
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkButton(
            entete,
            text="↻ Actualiser",
            width=110,
            height=34,
            corner_radius=8,
            fg_color="#334155",
            hover_color="#475569",
            command=self.charger_bourses
        ).grid(row=0, column=1)

        # STYLE DU TABLEAU
        self.configurer_style_tableau()

        zone = ctk.CTkFrame(
            cadre,
            fg_color="#0F172A",
            corner_radius=9
        )

        zone.grid(
            row=1,
            column=0,
            padx=16,
            pady=5,
            sticky="nsew"
        )

        zone.grid_columnconfigure(0, weight=1)
        zone.grid_rowconfigure(0, weight=1)

        colonnes = (
            "id",
            "matricule",
            "nom",
            "prenom",
            "organisme",
            "mention",
            "montant",
            "debut",
            "fin",
            "statut"
        )

        self.tableau = ttk.Treeview(
            zone,
            columns=colonnes,
            show="headings",
            style="Bourse.Treeview",
            selectmode="browse"
        )

        titres = {
            "id": "ID",
            "matricule": "Matricule",
            "nom": "Nom",
            "prenom": "Prénom",
            "organisme": "Organisme",
            "mention": "Mention",
            "montant": "Montant",
            "debut": "Début",
            "fin": "Fin",
            "statut": "Statut"
        }

        largeurs = {
            "id": 55,
            "matricule": 115,
            "nom": 145,
            "prenom": 145,
            "organisme": 160,
            "mention": 110,
            "montant": 135,
            "debut": 110,
            "fin": 110,
            "statut": 105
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

        scrollbar_y = ttk.Scrollbar(
            zone,
            orient="vertical",
            command=self.tableau.yview
        )

        scrollbar_x = ttk.Scrollbar(
            zone,
            orient="horizontal",
            command=self.tableau.xview
        )

        self.tableau.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.tableau.grid(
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

        self.tableau.tag_configure(
            "active",
            foreground="#4ADE80"
        )

        self.tableau.tag_configure(
            "suspendue",
            foreground="#F87171"
        )

        self.tableau.tag_configure(
            "terminee",
            foreground="#FBBF24"
        )

        self.tableau.bind(
            "<<TreeviewSelect>>",
            self.selectionner_bourse
        )

        # BOUTONS D'ACTION
        actions = ctk.CTkFrame(
            cadre,
            fg_color="transparent"
        )

        actions.grid(
            row=2,
            column=0,
            padx=15,
            pady=18,
            sticky="ew"
        )

        actions.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        boutons = [
            ("Modifier", "#2563EB", self.modifier_bourse),
            ("Suspendre", "#D97706",
             lambda: self.changer_statut("Suspendue")),
            ("Réactiver", "#16A34A",
             lambda: self.changer_statut("Active")),
            ("Supprimer", "#DC2626", self.supprimer_bourse)
        ]

        for i, (texte, couleur, commande) in enumerate(boutons):

            ctk.CTkButton(
                actions,
                text=texte,
                height=38,
                corner_radius=8,
                font=("Arial", 11, "bold"),
                fg_color=couleur,
                hover_color=couleur,
                command=commande
            ).grid(
                row=0,
                column=i,
                padx=4,
                sticky="ew"
            )

    # ==================================
    # STYLE DU TABLEAU
    # ==================================

    def configurer_style_tableau(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Bourse.Treeview",
            background="#172338",
            foreground="#E2E8F0",
            fieldbackground="#172338",
            rowheight=39,
            borderwidth=0,
            font=("Arial", 10)
        )

        style.configure(
            "Bourse.Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=12,
            relief="flat"
        )

        style.map(
            "Bourse.Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

        style.map(
            "Bourse.Treeview.Heading",
            background=[("active", "#475569")]
        )

    # ==================================
    # FORMULAIRE
    # ==================================

    def creer_formulaire(self, parent):

        cadre = ctk.CTkFrame(
            parent,
            fg_color="#1E293B",
            corner_radius=14,
            border_width=1,
            border_color="#334155"
        )

        cadre.grid(
            row=0,
            column=1,
            padx=(12, 0),
            pady=5,
            sticky="nsew"
        )

        cadre.grid_columnconfigure(0, weight=1)
        cadre.grid_rowconfigure(1, weight=1)

        # TITRE
        entete = ctk.CTkFrame(
            cadre,
            fg_color="transparent"
        )

        entete.grid(
            row=0,
            column=0,
            padx=22,
            pady=(20, 10),
            sticky="ew"
        )

        ctk.CTkLabel(
            entete,
            text="＋ Attribution d'une bourse",
            font=("Arial", 19, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            entete,
            text="Renseigne les informations nécessaires",
            font=("Arial", 11),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(6, 0))

        # ZONE SCROLLABLE
        formulaire = ctk.CTkScrollableFrame(
            cadre,
            fg_color="transparent",
            scrollbar_button_color="#475569",
            scrollbar_button_hover_color="#64748B"
        )

        formulaire.grid(
            row=1,
            column=0,
            padx=12,
            pady=5,
            sticky="nsew"
        )

        formulaire.grid_columnconfigure(0, weight=1)

        def creer_label(texte):

            ctk.CTkLabel(
                formulaire,
                text=texte,
                font=("Arial", 11, "bold"),
                text_color="#CBD5E1"
            ).pack(
                anchor="w",
                padx=10,
                pady=(12, 5)
            )

        # ETUDIANT
        creer_label("Étudiant")

        self.champ_etudiant = ctk.CTkComboBox(
            formulaire,
            values=[],
            height=42,
            corner_radius=8,
            font=("Arial", 12),
            dropdown_font=("Arial", 12),
            border_color="#475569",
            fg_color="#0F172A",
            button_color="#334155"
        )

        self.champ_etudiant.pack(
            fill="x",
            padx=10
        )

        # ORGANISME
        creer_label("Organisme")

        self.champ_organisme = ctk.CTkComboBox(
            formulaire,
            values=[],
            height=42,
            corner_radius=8,
            font=("Arial", 12),
            border_color="#475569",
            fg_color="#0F172A",
            button_color="#334155"
        )

        self.champ_organisme.pack(
            fill="x",
            padx=10
        )

        # MENTION
        creer_label("Mention")

        self.champ_mention = ctk.CTkComboBox(
            formulaire,
            values=[
                "Passable",
                "Assez Bien",
                "Bien",
                "Très Bien",
                "Excellent"
            ],
            height=42,
            corner_radius=8,
            border_color="#475569",
            fg_color="#0F172A",
            button_color="#334155"
        )

        self.champ_mention.pack(
            fill="x",
            padx=10
        )

        # MONTANT
        creer_label("Montant mensuel (FCFA)")

        self.champ_montant = ctk.CTkEntry(
            formulaire,
            placeholder_text="Exemple : 50000",
            height=42,
            corner_radius=8,
            border_color="#475569",
            fg_color="#0F172A"
        )

        self.champ_montant.pack(
            fill="x",
            padx=10
        )

        # DATE DEBUT
        creer_label("Date de début")

        self.champ_debut = ctk.CTkEntry(
            formulaire,
            placeholder_text="AAAA-MM-JJ",
            height=42,
            corner_radius=8,
            border_color="#475569",
            fg_color="#0F172A"
        )

        self.champ_debut.pack(
            fill="x",
            padx=10
        )

        # DATE FIN
        creer_label("Date de fin")

        self.champ_fin = ctk.CTkEntry(
            formulaire,
            placeholder_text="AAAA-MM-JJ",
            height=42,
            corner_radius=8,
            border_color="#475569",
            fg_color="#0F172A"
        )

        self.champ_fin.pack(
            fill="x",
            padx=10
        )

        # STATUT
        creer_label("Statut de la bourse")

        self.champ_statut = ctk.CTkComboBox(
            formulaire,
            values=["Active", "Suspendue", "Terminée"],
            height=42,
            corner_radius=8,
            border_color="#475569",
            fg_color="#0F172A",
            button_color="#334155"
        )

        self.champ_statut.set("Active")

        self.champ_statut.pack(
            fill="x",
            padx=10
        )

        # BOUTONS
        self.bouton_ajouter = ctk.CTkButton(
            formulaire,
            text="＋ Attribuer la bourse",
            height=45,
            corner_radius=9,
            font=("Arial", 12, "bold"),
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.ajouter_bourse
        )

        self.bouton_ajouter.pack(
            fill="x",
            padx=10,
            pady=(25, 8)
        )

        self.bouton_annuler = ctk.CTkButton(
            formulaire,
            text="Annuler / Vider",
            height=40,
            corner_radius=9,
            fg_color="#475569",
            hover_color="#334155",
            command=self.vider_formulaire
        )

        self.bouton_annuler.pack(
            fill="x",
            padx=10,
            pady=(5, 20)
        )

    # ==================================
    # CHARGEMENT DES CHOIX
    # ==================================

    def charger_choix(self):

        etudiants = self.controller.afficher_etudiants()
        organismes = self.controller.afficher_organismes()

        self.etudiants = {
            f"{e[1]} - {e[2]} {e[3]}": e[0]
            for e in etudiants
        }

        self.organismes = {
            o[1]: o[0]
            for o in organismes
        }

        self.champ_etudiant.configure(
            values=list(self.etudiants.keys())
        )

        self.champ_organisme.configure(
            values=list(self.organismes.keys())
        )

    # ==================================
    # VALIDATION DU FORMULAIRE
    # ==================================

    def valider_formulaire(self):

        nom_etudiant = self.champ_etudiant.get().strip()
        nom_organisme = self.champ_organisme.get().strip()

        if nom_etudiant not in self.etudiants:
            raise ValueError("Sélectionne un étudiant valide.")

        if nom_organisme not in self.organismes:
            raise ValueError("Sélectionne un organisme valide.")

        mention = self.champ_mention.get().strip()
        statut = self.champ_statut.get().strip()

        if not mention or not statut:
            raise ValueError("Tous les champs obligatoires doivent être remplis.")

        try:
            montant = float(
                self.champ_montant.get()
                .replace(" ", "")
                .replace(",", "")
            )
        except ValueError:
            raise ValueError("Le montant doit être un nombre valide.")

        if montant <= 0:
            raise ValueError("Le montant doit être supérieur à zéro.")

        debut = self.champ_debut.get().strip()
        fin = self.champ_fin.get().strip()

        try:
            date_debut = datetime.strptime(debut, "%Y-%m-%d")
            date_fin = datetime.strptime(fin, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Les dates doivent respecter le format AAAA-MM-JJ.")

        if date_debut > date_fin:
            raise ValueError("La date de fin doit être après la date de début.")

        bourse = Bourse(
            self.etudiants[nom_etudiant],
            self.organismes[nom_organisme],
            mention,
            montant,
            debut,
            fin
        )

        return bourse, statut

    # ==================================
    # AJOUTER UNE BOURSE
    # ==================================

    def ajouter_bourse(self):

        try:

            bourse, statut = self.valider_formulaire()
            bourse.statut = statut

            if self.controller.ajouter(bourse):

                messagebox.showinfo(
                    "Succès",
                    "Bourse attribuée avec succès !"
                )

                self.vider_formulaire()
                self.charger_bourses()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Impossible d'attribuer la bourse."
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

    # ==================================
    # AFFICHER LES BOURSES
    # ==================================

    def charger_bourses(self):

        for element in self.tableau.get_children():
            self.tableau.delete(element)

        bourses = self.controller.afficher_tous()

        for bourse in bourses:

            valeurs = list(bourse)

            try:
                valeurs[6] = f"{float(valeurs[6]):,.0f} FCFA"
            except (ValueError, TypeError):
                pass

            statut = str(bourse[9]).strip().lower()

            if statut == "active":
                tag = "active"
            elif statut == "suspendue":
                tag = "suspendue"
            else:
                tag = "terminee"

            self.tableau.insert(
                "",
                "end",
                values=valeurs,
                tags=(tag,)
            )

        self.bourse_selectionnee = None
        self.actualiser_statistiques()

    # ==================================
    # ACTUALISER LES STATISTIQUES
    # ==================================

    def actualiser_statistiques(self):

        stats = self.controller.statistiques()

        total, actives, suspendues, terminees, montant = stats

        self.cartes["total"].configure(
            text=str(total or 0)
        )

        self.cartes["actives"].configure(
            text=str(actives or 0)
        )

        self.cartes["suspendues"].configure(
            text=str(suspendues or 0)
        )

        self.cartes["terminees"].configure(
            text=str(terminees or 0)
        )

        self.cartes["montant"].configure(
            text=f"{montant or 0:,.0f} FCFA"
        )

    # ==================================
    # SELECTIONNER UNE BOURSE
    # ==================================

    def selectionner_bourse(self, event):

        selection = self.tableau.selection()

        if selection:

            self.bourse_selectionnee = self.tableau.item(
                selection[0],
                "values"
            )

    # ==================================
    # MODIFIER UNE BOURSE
    # ==================================

    def modifier_bourse(self):

        if not self.bourse_selectionnee:

            messagebox.showwarning(
                "Attention",
                "Sélectionne une bourse dans le tableau."
            )
            return

        b = self.bourse_selectionnee

        matricule = b[1]
        organisme_nom = b[4]

        etudiant_nom = next(
            (
                nom for nom in self.etudiants
                if nom.startswith(matricule + " - ")
            ),
            None
        )

        if not etudiant_nom or organisme_nom not in self.organismes:

            messagebox.showerror(
                "Erreur",
                "Impossible de retrouver les informations."
            )
            return

        self.champ_etudiant.set(etudiant_nom)
        self.champ_organisme.set(organisme_nom)
        self.champ_mention.set(b[5])

        montant = str(b[6])
        montant = montant.replace(" FCFA", "")
        montant = montant.replace(",", "").replace(" ", "")

        self.champ_montant.delete(0, "end")
        self.champ_montant.insert(0, montant)

        self.champ_debut.delete(0, "end")
        self.champ_debut.insert(0, b[7])

        self.champ_fin.delete(0, "end")
        self.champ_fin.insert(0, b[8])

        self.champ_statut.set(b[9])

        self.bouton_ajouter.configure(
            text="Enregistrer les modifications",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.enregistrer_modification
        )

        self.champ_etudiant.focus_set()

    # ==================================
    # ENREGISTRER MODIFICATION
    # ==================================

    def enregistrer_modification(self):

        try:

            b = self.bourse_selectionnee

            if not b:
                raise ValueError("Aucune bourse sélectionnée.")

            nouvelle_bourse, statut = self.valider_formulaire()
            nouvelle_bourse.statut = statut

            resultat = self.controller.modifier(
                int(b[0]),
                nouvelle_bourse
            )

            if resultat:

                messagebox.showinfo(
                    "Succès",
                    "Bourse modifiée avec succès."
                )

                self.vider_formulaire()
                self.charger_bourses()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Modification impossible."
                )

        except ValueError as erreur:

            messagebox.showwarning(
                "Vérification",
                str(erreur)
            )

    # ==================================
    # CHANGER LE STATUT
    # ==================================

    def changer_statut(self, statut):

        if not self.bourse_selectionnee:

            messagebox.showwarning(
                "Attention",
                "Sélectionne une bourse."
            )
            return

        bourse_id = int(self.bourse_selectionnee[0])

        if self.controller.modifier_statut(bourse_id, statut):

            messagebox.showinfo(
                "Succès",
                f"Bourse {statut.lower()} avec succès."
            )

            self.vider_formulaire()
            self.charger_bourses()

        else:

            messagebox.showerror(
                "Erreur",
                "Impossible de modifier le statut."
            )

    # ==================================
    # SUPPRIMER UNE BOURSE
    # ==================================

    def supprimer_bourse(self):

        if not self.bourse_selectionnee:

            messagebox.showwarning(
                "Attention",
                "Sélectionne une bourse."
            )
            return

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Veux-tu vraiment supprimer cette bourse ?"
        )

        if confirmation:

            bourse_id = int(self.bourse_selectionnee[0])

            if self.controller.supprimer(bourse_id):

                messagebox.showinfo(
                    "Succès",
                    "Bourse supprimée avec succès."
                )

                self.vider_formulaire()
                self.charger_bourses()

            else:

                messagebox.showerror(
                    "Erreur",
                    "Suppression impossible."
                )

    # ==================================
    # VIDER LE FORMULAIRE
    # ==================================

    def vider_formulaire(self):

        self.champ_etudiant.set("")
        self.champ_organisme.set("")
        self.champ_mention.set("")
        self.champ_statut.set("Active")

        for champ in [
            self.champ_montant,
            self.champ_debut,
            self.champ_fin
        ]:
            champ.delete(0, "end")

        self.bourse_selectionnee = None

        self.bouton_ajouter.configure(
            text="＋ Attribuer la bourse",
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.ajouter_bourse
        )

        for element in self.tableau.selection():
            self.tableau.selection_remove(element)
