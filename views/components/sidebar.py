
import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, parent, afficher_page, role=None):

        super().__init__(
            parent,
            width=250,
            corner_radius=0,
            fg_color="#111827"
        )

        self.parent = parent
        self.afficher_page = afficher_page

        self.page_active = None
        self.boutons = {}
        self.sections = []

        self.largeur_ouverte = 250
        self.largeur_fermee = 75
        self.largeur_actuelle = 250

        self.est_reduite = False
        self.animation_en_cours = False

        self.pack_propagate(False)

        # UTILISATEUR CONNECTE

        self.utilisateur = getattr(
            parent,
            "utilisateur_connecte",
            None
        )

        if isinstance(self.utilisateur, dict):

            self.nom_utilisateur = self.utilisateur.get(
                "nom_utilisateur",
                "Utilisateur"
            )

        elif isinstance(self.utilisateur, (tuple, list)):

            self.nom_utilisateur = (
                self.utilisateur[1]
                if len(self.utilisateur) > 1
                else "Utilisateur"
            )

        else:

            self.nom_utilisateur = "Utilisateur"

        self.role = role or getattr(
            parent,
            "role",
            "Agent"
        )

        # PERMISSIONS

        self.permissions = {

            "Administrateur": [
                "dashboard",
                "etudiants",
                "organismes",
                "dossiers",
                "bourses",
                "paiements",
                "automatisation",
                "statistiques",
                "utilisateurs",
                "historique"
            ],

            "Agent": [
                "dashboard",
                "etudiants",
                "organismes",
                "dossiers",
                "bourses",
                "paiements",
                "automatisation",
                "statistiques"
            ]
        }

        self.pages_autorisees = self.permissions.get(
            self.role,
            self.permissions["Agent"]
        )

        # HEADER

        self.header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.header.pack(
            fill="x",
            padx=15,
            pady=(25, 20)
        )

        # BOUTON LOGO / REDUCTION

        self.logo = ctk.CTkButton(
            self.header,
            text="GB",
            width=48,
            height=48,
            corner_radius=12,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="white",
            font=("Arial", 19, "bold"),
            command=self.toggle
        )

        self.logo.pack(side="left", padx=(0, 12))

        self.infos = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )

        self.infos.pack(side="left")

        ctk.CTkLabel(
            self.infos,
            text="GESTION",
            font=("Arial", 16, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.infos,
            text="DES BOURSES",
            font=("Arial", 11),
            text_color="#60A5FA"
        ).pack(anchor="w")

        self.separateur = ctk.CTkFrame(
            self,
            height=1,
            fg_color="#273449"
        )

        self.separateur.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        # NAVIGATION

        self.creer_section("PRINCIPAL")

        self.creer_bouton(
            "⌂", "Tableau de bord", "dashboard"
        )

        self.creer_section("GESTION SCOLAIRE")

        self.creer_bouton(
            "♙", "Étudiants", "etudiants"
        )

        self.creer_bouton(
            "▣", "Organismes", "organismes"
        )

        self.creer_bouton(
            "▤", "Dossiers", "dossiers"
        )

        self.creer_section("GESTION FINANCIÈRE")

        self.creer_bouton(
            "◆", "Bourses", "bourses"
        )

        self.creer_bouton(
            "▣", "Paiements", "paiements"
        )

        # NOUVELLE FONCTIONNALITE

        self.creer_bouton(
            "⚙", "Automatisation", "automatisation"
        )

        self.creer_section("ANALYSE")

        self.creer_bouton(
            "▥", "Statistiques", "statistiques"
        )

        # ADMINISTRATION

        if self.role == "Administrateur":

            self.creer_section("ADMINISTRATION")

            self.creer_bouton(
                "♙", "Utilisateurs", "utilisateurs"
            )

            self.creer_bouton(
                "▤", "Historique", "historique"
            )

        # ESPACE FLEXIBLE

        self.espace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.espace.pack(
            fill="both",
            expand=True
        )

        # SEPARATEUR PROFIL

        self.separateur_profil = ctk.CTkFrame(
            self,
            height=1,
            fg_color="#273449"
        )

        self.separateur_profil.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # PROFIL

        self.profil = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )

        self.profil.pack(
            fill="x",
            padx=15,
            pady=(5, 12)
        )

        initiales = self.nom_utilisateur[:2].upper()

        self.avatar = ctk.CTkLabel(
            self.profil,
            text=initiales,
            width=38,
            height=38,
            corner_radius=20,
            fg_color="#2563EB",
            text_color="white",
            font=("Arial", 13, "bold")
        )

        self.avatar.pack(
            side="left",
            padx=10,
            pady=12
        )

        self.profil_infos = ctk.CTkFrame(
            self.profil,
            fg_color="transparent"
        )

        self.profil_infos.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            self.profil_infos,
            text=self.nom_utilisateur,
            font=("Arial", 12, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.profil_infos,
            text=self.role,
            font=("Arial", 10),
            text_color="#60A5FA"
        ).pack(anchor="w")

        # DECONNEXION

        self.btn_deconnexion = ctk.CTkButton(
            self,
            text="↪   Déconnexion",
            height=42,
            fg_color="transparent",
            hover_color="#7F1D1D",
            text_color="#F87171",
            anchor="w",
            font=("Arial", 13, "bold"),
            command=self.deconnexion
        )

        self.btn_deconnexion.pack(
            fill="x",
            padx=15,
            pady=(0, 20)
        )

        self.activer_page("dashboard")

    # =====================================
    # CREER UNE SECTION
    # =====================================

    def creer_section(self, titre):

        section = ctk.CTkLabel(
            self,
            text=titre,
            font=("Arial", 10, "bold"),
            text_color="#64748B"
        )

        section.pack(
            anchor="w",
            padx=25,
            pady=(12, 7)
        )

        self.sections.append({
            "widget": section,
            "titre": titre
        })

    # =====================================
    # CREER UN BOUTON
    # =====================================

    def creer_bouton(self, icone, texte, page):

        if page not in self.pages_autorisees:
            return

        bouton = ctk.CTkButton(
            self,
            text=f"   {icone}     {texte}",
            height=43,
            corner_radius=9,
            anchor="w",
            fg_color="transparent",
            hover_color="#1E3A5F",
            text_color="#CBD5E1",
            font=("Arial", 13),
            border_spacing=8,
            command=lambda p=page: self.changer_page(p)
        )

        bouton.pack(
            fill="x",
            padx=12,
            pady=2
        )

        self.boutons[page] = {
            "widget": bouton,
            "icone": icone,
            "texte": texte
        }

    # =====================================
    # NAVIGATION
    # =====================================

    def changer_page(self, page):

        if page not in self.pages_autorisees:
            return

        self.afficher_page(page)

    # =====================================
    # DECONNEXION
    # =====================================

    def deconnexion(self):

        self.parent.deconnexion()

    # =====================================
    # PAGE ACTIVE
    # =====================================

    def activer_page(self, page):

        self.page_active = page

        for nom, donnees in self.boutons.items():

            bouton = donnees["widget"]

            if self.est_reduite:

                texte = donnees["icone"]
                ancre = "center"

            else:

                texte = (
                    f"   {donnees['icone']}     "
                    f"{donnees['texte']}"
                )

                ancre = "w"

            if nom == page:

                bouton.configure(
                    text=texte,
                    anchor=ancre,
                    fg_color="#2563EB",
                    hover_color="#1D4ED8",
                    text_color="#FFFFFF",
                    font=("Arial", 13, "bold")
                )

            else:

                bouton.configure(
                    text=texte,
                    anchor=ancre,
                    fg_color="transparent",
                    hover_color="#1E3A5F",
                    text_color="#CBD5E1",
                    font=("Arial", 13)
                )

    # =====================================
    # MODE REDUIT
    # =====================================

    def changer_mode(self, reduit):

        self.est_reduite = reduit

        if reduit:

            self.infos.pack_forget()

            for section in self.sections:

                section["widget"].configure(text="")

                section["widget"].pack_configure(
                    pady=0
                )

            self.profil_infos.pack_forget()

            self.profil.pack_configure(
                padx=8
            )

            self.avatar.pack_configure(
                padx=10,
                pady=10
            )

            self.btn_deconnexion.configure(
                text="↪",
                anchor="center"
            )

            self.btn_deconnexion.pack_configure(
                padx=10
            )

            for donnees in self.boutons.values():

                donnees["widget"].pack_configure(
                    padx=8,
                    pady=3
                )

            self.header.pack_configure(
                padx=13,
                pady=(20, 15)
            )

            self.logo.pack_configure(
                padx=0
            )

        else:

            self.infos.pack(
                side="left"
            )

            for section in self.sections:

                section["widget"].configure(
                    text=section["titre"]
                )

                section["widget"].pack_configure(
                    pady=(12, 7)
                )

            self.profil_infos.pack(
                side="left",
                fill="x",
                expand=True
            )

            self.profil.pack_configure(
                padx=15
            )

            self.avatar.pack_configure(
                padx=10,
                pady=12
            )

            self.btn_deconnexion.configure(
                text="↪   Déconnexion",
                anchor="w"
            )

            self.btn_deconnexion.pack_configure(
                padx=15
            )

            for donnees in self.boutons.values():

                donnees["widget"].pack_configure(
                    padx=12,
                    pady=2
                )

            self.header.pack_configure(
                padx=15,
                pady=(25, 20)
            )

            self.logo.pack_configure(
                padx=(0, 12)
            )

        self.activer_page(
            self.page_active or "dashboard"
        )

    # =====================================
    # ANIMATION SIDEBAR
    # =====================================

    def toggle(self):

        if self.animation_en_cours:
            return

        self.animation_en_cours = True

        if self.est_reduite:

            self.changer_mode(False)

            cible = self.largeur_ouverte

        else:

            cible = self.largeur_fermee

        self.animer_largeur(cible)

    def animer_largeur(self, cible):

        difference = cible - self.largeur_actuelle

        if abs(difference) <= 15:

            self.largeur_actuelle = cible

            self.configure(width=cible)

            if cible == self.largeur_fermee:

                self.changer_mode(True)

            self.animation_en_cours = False

            return

        pas = 15 if difference > 0 else -15

        self.largeur_actuelle += pas

        self.configure(
            width=self.largeur_actuelle
        )

        self.after(
            10,
            lambda: self.animer_largeur(cible)
        )
