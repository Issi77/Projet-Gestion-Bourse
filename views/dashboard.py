
import customtkinter as ctk
from tkinter import messagebox

from controllers.dashboard_controller import DashboardController


class Dashboard(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = DashboardController()
        self.statistiques = {}

        self.creer_interface()
        self.actualiser_statistiques()

    # =================================
    # INTERFACE PRINCIPALE
    # =================================

    def creer_interface(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        # BIENVENUE
        bienvenue = ctk.CTkFrame(
            self,
            fg_color="#1E3A5F",
            corner_radius=15,
            height=145
        )

        bienvenue.grid(
            row=0,
            column=0,
            padx=25,
            pady=(25, 20),
            sticky="ew"
        )

        bienvenue.grid_columnconfigure(0, weight=1)
        bienvenue.grid_rowconfigure(0, weight=1)

        infos = ctk.CTkFrame(
            bienvenue,
            fg_color="transparent"
        )

        infos.grid(
            row=0,
            column=0,
            padx=25,
            pady=20,
            sticky="w"
        )

        ctk.CTkLabel(
            infos,
            text="Bienvenue dans votre espace de gestion !",
            font=("Arial", 22, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            infos,
            text="Suivez et gérez facilement les bourses, les étudiants et les paiements.",
            font=("Arial", 12),
            text_color="#CBD5E1"
        ).pack(anchor="w", pady=(8, 0))

        ctk.CTkButton(
            bienvenue,
            text="↻ Actualiser",
            width=115,
            height=35,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.actualiser_statistiques
        ).grid(
            row=0,
            column=1,
            padx=25
        )

        # TITRE STATISTIQUES
        titre_stats = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        titre_stats.grid(
            row=1,
            column=0,
            padx=25,
            pady=(5, 12),
            sticky="ew"
        )

        ctk.CTkLabel(
            titre_stats,
            text="Vue d'ensemble",
            font=("Arial", 19, "bold"),
            text_color="white"
        ).pack(side="left")

        ctk.CTkLabel(
            titre_stats,
            text="Indicateurs principaux",
            font=("Arial", 11),
            text_color="#64748B"
        ).pack(side="right")

        # CARTES STATISTIQUES
        self.zone_stats = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.zone_stats.grid(
            row=2,
            column=0,
            padx=20,
            sticky="ew"
        )

        self.zone_stats.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        self.cartes = []

        donnees_cartes = [
            ("♙", "Étudiants inscrits", "etudiants", "#2563EB"),
            ("◆", "Bourses accordées", "bourses", "#059669"),
            ("▤", "Dossiers en attente", "dossiers_attente", "#D97706"),
            ("✓", "Dossiers validés", "dossiers_valides", "#7C3AED")
        ]

        for colonne, (icone, titre, cle, couleur) in enumerate(donnees_cartes):

            carte = self.creer_carte(
                self.zone_stats,
                icone,
                titre,
                couleur,
                colonne
            )

            self.cartes.append((carte, cle, couleur))

        # PARTIE INFERIEURE
        bas = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        bas.grid(
            row=3,
            column=0,
            padx=25,
            pady=25,
            sticky="nsew"
        )

        bas.grid_columnconfigure(0, weight=2)
        bas.grid_columnconfigure(1, weight=1)
        bas.grid_rowconfigure(0, weight=1)

        # ACTIVITES RECENTES
        activites = ctk.CTkFrame(
            bas,
            fg_color="#1E293B",
            corner_radius=14
        )

        activites.grid(
            row=0,
            column=0,
            padx=(0, 10),
            sticky="nsew"
        )

        ctk.CTkLabel(
            activites,
            text="Activités récentes",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            activites,
            text="Suivi des opérations de votre application",
            font=("Arial", 11),
            text_color="#94A3B8"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        self.zone_activites = ctk.CTkFrame(
            activites,
            fg_color="transparent"
        )

        self.zone_activites.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.afficher_activites()

        # RACCOURCIS
        raccourcis = ctk.CTkFrame(
            bas,
            fg_color="#1E293B",
            corner_radius=14
        )

        raccourcis.grid(
            row=0,
            column=1,
            padx=(10, 0),
            sticky="nsew"
        )

        ctk.CTkLabel(
            raccourcis,
            text="Accès rapides",
            font=("Arial", 18, "bold"),
            text_color="white"
        ).pack(
            anchor="w",
            padx=18,
            pady=(20, 15)
        )

        actions = [
            ("+  Ajouter un étudiant", "etudiants"),
            ("▤  Gérer les dossiers", "dossiers"),
            ("◆  Gérer les bourses", "bourses"),
            ("₣  Consulter les paiements", "paiements")
        ]

        for texte, page in actions:

            ctk.CTkButton(
                raccourcis,
                text=texte,
                height=42,
                corner_radius=8,
                fg_color="#26364B",
                hover_color="#2563EB",
                text_color="#E2E8F0",
                anchor="w",
                font=("Arial", 12),
                command=lambda p=page: self.ouvrir_page(p)
            ).pack(
                fill="x",
                padx=15,
                pady=6
            )

    # =================================
    # CREER UNE CARTE
    # =================================

    def creer_carte(self, parent, icone, titre, couleur, colonne):

        carte = ctk.CTkFrame(
            parent,
            fg_color="#1E293B",
            corner_radius=14,
            height=140
        )

        carte.grid(
            row=0,
            column=colonne,
            padx=6,
            pady=5,
            sticky="nsew"
        )

        carte.pack_propagate(False)

        haut = ctk.CTkFrame(
            carte,
            fg_color="transparent"
        )

        haut.pack(
            fill="x",
            padx=15,
            pady=(15, 8)
        )

        ctk.CTkLabel(
            haut,
            text=icone,
            width=38,
            height=38,
            corner_radius=10,
            fg_color=couleur,
            text_color="white",
            font=("Arial", 19, "bold")
        ).pack(side="left")

        ctk.CTkLabel(
            carte,
            text=titre,
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(
            anchor="w",
            padx=15
        )

        valeur = ctk.CTkLabel(
            carte,
            text="0",
            font=("Arial", 27, "bold"),
            text_color="white"
        )

        valeur.pack(
            anchor="w",
            padx=15,
            pady=(5, 0)
        )

        carte.valeur_label = valeur

        return carte

    # =================================
    # ACTUALISER LES STATISTIQUES
    # =================================

    def actualiser_statistiques(self):

        try:

            self.statistiques = self.controller.obtenir_statistiques()

            for carte, cle, couleur in self.cartes:

                valeur = self.statistiques.get(cle, 0)

                carte.valeur_label.configure(
                    text=str(valeur)
                )

        except Exception as erreur:

            messagebox.showerror(
                "Erreur",
                f"Impossible de charger les statistiques :\n{erreur}"
            )

    # =================================
    # ACTIVITES RECENTES
    # =================================

    def afficher_activites(self):

        ctk.CTkLabel(
            self.zone_activites,
            text="◷",
            font=("Arial", 35),
            text_color="#64748B"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.zone_activites,
            text="Aucune activité récente",
            font=("Arial", 14, "bold"),
            text_color="#CBD5E1"
        ).pack()

        ctk.CTkLabel(
            self.zone_activites,
            text="Les nouvelles opérations apparaîtront ici.",
            font=("Arial", 11),
            text_color="#64748B"
        ).pack(pady=5)

    # =================================
    # NAVIGATION
    # =================================

    def ouvrir_page(self, page):

        fenetre = self.winfo_toplevel()

        if hasattr(fenetre, "afficher_page"):

            fenetre.afficher_page(page)
