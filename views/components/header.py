
import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox


class Header(ctk.CTkFrame):

    def __init__(self, parent, basculer_sidebar=None):

        super().__init__(
            parent,
            height=85,
            fg_color="#111827",
            corner_radius=12
        )

        self.parent = parent
        self.basculer_sidebar = basculer_sidebar

        self.pack_propagate(False)
        self.grid_columnconfigure(1, weight=1)

        self.titres = {
            "dashboard": "Tableau de bord",
            "etudiants": "Gestion des étudiants",
            "organismes": "Gestion des organismes",
            "dossiers": "Gestion des dossiers",
            "bourses": "Gestion des bourses",
            "paiements": "Gestion des paiements",
            "statistiques": "Statistiques",
            "automatisation": "Automatisation mensuelle",
            "utilisateurs": "Gestion des utilisateurs",
            "historique": "Historique des activités",
            "parametres": "Paramètres"
        }

        # PARTIE GAUCHE
        gauche = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        gauche.grid(
            row=0,
            column=0,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.btn_menu = ctk.CTkButton(
            gauche,
            text="☰",
            width=42,
            height=40,
            font=("Arial", 22),
            fg_color="#1E293B",
            hover_color="#2563EB",
            command=self.toggle_sidebar
        )
        self.btn_menu.pack(side="left", padx=(0, 15))

        titres_frame = ctk.CTkFrame(
            gauche,
            fg_color="transparent"
        )
        titres_frame.pack(side="left")

        self.titre = ctk.CTkLabel(
            titres_frame,
            text="Tableau de bord",
            font=("Arial", 21, "bold"),
            text_color="white"
        )
        self.titre.pack(anchor="w")

        self.breadcrumb = ctk.CTkLabel(
            titres_frame,
            text="Accueil / Tableau de bord",
            font=("Arial", 11),
            text_color="#94A3B8"
        )
        self.breadcrumb.pack(anchor="w", pady=(3, 0))

        # PARTIE DROITE
        droite = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        droite.grid(
            row=0,
            column=2,
            padx=18,
            pady=10,
            sticky="e"
        )

        # DATE ET HEURE
        date_frame = ctk.CTkFrame(
            droite,
            fg_color="transparent"
        )
        date_frame.pack(side="left", padx=8)

        self.date_label = ctk.CTkLabel(
            date_frame,
            text="",
            font=("Arial", 11, "bold"),
            text_color="#CBD5E1"
        )
        self.date_label.pack()

        self.heure_label = ctk.CTkLabel(
            date_frame,
            text="",
            font=("Arial", 10),
            text_color="#64748B"
        )
        self.heure_label.pack()

        self.actualiser_heure()

        # RECHERCHE
        self.recherche = ctk.CTkEntry(
            droite,
            width=160,
            height=36,
            placeholder_text="⌕ Rechercher...",
            fg_color="#1E293B",
            border_color="#334155",
            text_color="white",
            corner_radius=8
        )
        self.recherche.pack(side="left", padx=10)

        # NOTIFICATIONS
        self.notification = ctk.CTkButton(
            droite,
            text="♧",
            width=38,
            height=36,
            fg_color="#1E293B",
            hover_color="#2563EB",
            text_color="white",
            font=("Arial", 19),
            corner_radius=8,
            command=self.afficher_notification
        )
        self.notification.pack(side="left", padx=5)

        # PROFIL UTILISATEUR
        profil = ctk.CTkFrame(
            droite,
            fg_color="transparent"
        )
        profil.pack(side="left", padx=(10, 0))

        self.avatar = ctk.CTkLabel(
            profil,
            text="AD",
            width=38,
            height=38,
            corner_radius=20,
            fg_color="#2563EB",
            text_color="white",
            font=("Arial", 13, "bold")
        )
        self.avatar.pack(side="left", padx=5)

        infos = ctk.CTkFrame(
            profil,
            fg_color="transparent"
        )
        infos.pack(side="left")

        self.nom_label = ctk.CTkLabel(
            infos,
            text="Utilisateur",
            font=("Arial", 11, "bold"),
            text_color="white"
        )
        self.nom_label.pack(anchor="w")

        self.role_label = ctk.CTkLabel(
            infos,
            text="Agent",
            font=("Arial", 9),
            text_color="#94A3B8"
        )
        self.role_label.pack(anchor="w")

        self.actualiser_profil()

    # SIDEBAR
    def toggle_sidebar(self):

        if self.basculer_sidebar:
            self.basculer_sidebar()

    # TITRE DE LA PAGE
    def changer_titre(self, page):

        titre = self.titres.get(
            page,
            page.replace("_", " ").title()
        )

        self.titre.configure(text=titre)

        self.breadcrumb.configure(
            text=f"Accueil / {titre}"
        )

    # PROFIL
    def actualiser_profil(self):

        utilisateur = getattr(
            self.parent,
            "utilisateur_connecte",
            None
        )

        role = getattr(
            self.parent,
            "role",
            "Agent"
        )

        nom = "Utilisateur"

        if isinstance(utilisateur, dict):

            nom = (
                utilisateur.get("nom_utilisateur")
                or utilisateur.get("nom")
                or "Utilisateur"
            )

        elif isinstance(utilisateur, (tuple, list)):

            if len(utilisateur) > 1:
                nom = utilisateur[1]

        elif isinstance(utilisateur, str):

            nom = utilisateur

        initiales = str(nom)[:2].upper()

        self.nom_label.configure(text=str(nom))
        self.role_label.configure(text=str(role))
        self.avatar.configure(text=initiales)

    # DATE ET HEURE
    def actualiser_heure(self):

        maintenant = datetime.now()

        self.date_label.configure(
            text=maintenant.strftime("%d/%m/%Y")
        )

        self.heure_label.configure(
            text=maintenant.strftime("%H:%M:%S")
        )

        self.after(1000, self.actualiser_heure)

    # NOTIFICATIONS
    def afficher_notification(self):

        messagebox.showinfo(
            "Notifications",
            "Aucune nouvelle notification."
        )
