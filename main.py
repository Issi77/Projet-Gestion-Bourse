
import customtkinter as ctk
from tkinter import messagebox
import traceback

from views.login_views import LoginView

from views.components.sidebar import Sidebar
from views.components.header import Header

from views.dashboard import Dashboard
from views.dossier_views import DossierViews
from views.organisme_views import OrganismeViews
from views.etudiant_views import EtudiantViews
from views.bourse_views import BourseView
from views.paiement_views import PaiementViews
from views.statistique_views import StatistiqueView
from views.automatisation_views import AutomatisationViews


class Application(ctk.CTk):

    def __init__(self):

        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Gestion des Bourses")
        self.geometry("1350x800")
        self.minsize(1100, 700)
        self.configure(fg_color="#0F172A")

        self.utilisateur_connecte = None
        self.role = None
        self.page_actuelle = None
        self.vue_actuelle = None

        # ==================================
        # PERMISSIONS
        # ==================================

        self.permissions = {

            "Administrateur": [
                "dashboard",
                "etudiants",
                "dossiers",
                "organismes",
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
                "dossiers",
                "organismes",
                "bourses",
                "paiements",
                "automatisation",
                "statistiques"
            ]
        }

        # ==================================
        # PAGES
        # ==================================

        self.pages = {

            "dashboard": Dashboard,
            "etudiants": EtudiantViews,
            "dossiers": DossierViews,
            "organismes": OrganismeViews,
            "bourses": BourseView,
            "paiements": PaiementViews,
            "automatisation": AutomatisationViews,
            "statistiques": StatistiqueView
        }

        # ==================================
        # TITRES
        # ==================================

        self.titres = {

            "dashboard": "Tableau de bord",
            "etudiants": "Gestion des étudiants",
            "dossiers": "Gestion des dossiers",
            "organismes": "Gestion des organismes",
            "bourses": "Gestion des bourses",
            "paiements": "Gestion des paiements",
            "automatisation": "Automatisation mensuelle",
            "statistiques": "Statistiques",
            "utilisateurs": "Gestion des utilisateurs",
            "historique": "Historique"
        }

        self.afficher_connexion()

    # ==================================
    # CONNEXION
    # ==================================

    def afficher_connexion(self):

        self.nettoyer_fenetre()

        try:

            self.login_view = LoginView(
                self,
                self.connexion_reussie
            )

            self.login_view.pack(
                fill="both",
                expand=True
            )

        except Exception as erreur:

            self.afficher_erreur_fatale(
                "Erreur de connexion",
                erreur
            )

    # ==================================
    # NETTOYAGE
    # ==================================

    def nettoyer_fenetre(self):

        for widget in self.winfo_children():

            try:
                widget.destroy()

            except Exception:
                pass

    def nettoyer_contenu(self):

        if hasattr(self, "contenu"):

            for widget in self.contenu.winfo_children():

                try:
                    widget.destroy()

                except Exception:
                    pass

        self.vue_actuelle = None

    # ==================================
    # RECUPERATION DU ROLE
    # ==================================

    def recuperer_role(self, informations):

        if isinstance(informations, dict):

            return informations.get("role", "Agent")

        if isinstance(informations, (tuple, list)):

            if len(informations) >= 4:

                return informations[3]

        return "Agent"

    # ==================================
    # CONNEXION REUSSIE
    # ==================================

    def connexion_reussie(self, informations):

        try:

            self.utilisateur_connecte = informations
            self.role = self.recuperer_role(informations)

            if self.role not in self.permissions:

                self.role = "Agent"

            self.afficher_application()

        except Exception as erreur:

            traceback.print_exc()

            messagebox.showerror(
                "Erreur de connexion",
                str(erreur)
            )

    # ==================================
    # INTERFACE PRINCIPALE
    # ==================================

    def afficher_application(self):

        self.nettoyer_fenetre()

        try:

            self.grid_columnconfigure(0, weight=0)
            self.grid_columnconfigure(1, weight=1)
            self.grid_rowconfigure(0, weight=1)

            # SIDEBAR

            self.sidebar = Sidebar(
                self,
                self.changer_page,
                self.role
            )

            self.sidebar.grid(
                row=0,
                column=0,
                sticky="ns"
            )

            # ZONE PRINCIPALE

            self.zone_principale = ctk.CTkFrame(
                self,
                fg_color="#0F172A",
                corner_radius=0
            )

            self.zone_principale.grid(
                row=0,
                column=1,
                sticky="nsew",
                padx=15,
                pady=15
            )

            self.zone_principale.grid_columnconfigure(
                0,
                weight=1
            )

            self.zone_principale.grid_rowconfigure(
                1,
                weight=1
            )

            # HEADER

            self.header = Header(
                self.zone_principale
            )

            self.header.grid(
                row=0,
                column=0,
                sticky="ew",
                pady=(0, 15)
            )

            # CONTENU

            self.contenu = ctk.CTkFrame(
                self.zone_principale,
                fg_color="#0F172A",
                corner_radius=0
            )

            self.contenu.grid(
                row=1,
                column=0,
                sticky="nsew"
            )

            self.changer_page("dashboard")

        except Exception as erreur:

            self.afficher_erreur_fatale(
                "Erreur de chargement",
                erreur
            )

    # ==================================
    # NAVIGATION
    # ==================================

    def changer_page(self, page):

        if page == "deconnexion":

            self.deconnexion()
            return

        if not hasattr(self, "contenu"):

            return

        if page not in self.permissions.get(self.role, []):

            messagebox.showwarning(
                "Accès refusé",
                "Vous n'avez pas l'autorisation d'accéder à cette page."
            )

            return

        try:

            self.nettoyer_contenu()

            # TITRE

            titre = self.titres.get(
                page,
                "Page inconnue"
            )

            self.header.changer_titre(page)

            # SIDEBAR

            if hasattr(self.sidebar, "activer_page"):

                self.sidebar.activer_page(page)

            # RECUPERATION DE LA VUE

            vue_classe = self.pages.get(page)

            if vue_classe is None:

                self.afficher_page_indisponible(titre)
                self.page_actuelle = page
                return

            # CREATION DE LA VUE

            nouvelle_vue = vue_classe(
                self.contenu
            )

            nouvelle_vue.pack(
                fill="both",
                expand=True
            )

            self.vue_actuelle = nouvelle_vue
            self.page_actuelle = page

        except Exception as erreur:

            details = traceback.format_exc()

            print(details)

            self.afficher_erreur_vue(
                page,
                erreur,
                details
            )

    # ==================================
    # PAGE INDISPONIBLE
    # ==================================

    def afficher_page_indisponible(self, titre):

        self.nettoyer_contenu()

        cadre = ctk.CTkFrame(
            self.contenu,
            fg_color="#1E293B",
            corner_radius=15
        )

        cadre.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ctk.CTkLabel(
            cadre,
            text=titre,
            font=("Arial", 28, "bold")
        ).pack(pady=(100, 15))

        ctk.CTkLabel(
            cadre,
            text="Cette fonctionnalité sera bientôt disponible.",
            font=("Arial", 15),
            text_color="#94A3B8"
        ).pack()

    # ==================================
    # AFFICHAGE DES ERREURS DES VUES
    # ==================================

    def afficher_erreur_vue(self, page, erreur, details):

        self.nettoyer_contenu()

        cadre = ctk.CTkFrame(
            self.contenu,
            fg_color="#1E293B",
            corner_radius=15
        )

        cadre.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ctk.CTkLabel(
            cadre,
            text="Impossible de charger cette page",
            font=("Arial", 24, "bold"),
            text_color="#F87171"
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            cadre,
            text=f"Page : {page}",
            font=("Arial", 15)
        ).pack(pady=5)

        ctk.CTkLabel(
            cadre,
            text=str(erreur),
            font=("Arial", 13),
            text_color="#FCA5A5",
            wraplength=750
        ).pack(padx=20, pady=10)

        zone_erreur = ctk.CTkTextbox(
            cadre,
            height=220,
            fg_color="#0F172A",
            text_color="#E2E8F0"
        )

        zone_erreur.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        zone_erreur.insert("1.0", details)
        zone_erreur.configure(state="disabled")

        ctk.CTkButton(
            cadre,
            text="Réessayer",
            command=lambda: self.changer_page(page)
        ).pack(pady=10)

        ctk.CTkButton(
            cadre,
            text="Retour au tableau de bord",
            fg_color="#334155",
            hover_color="#475569",
            command=lambda: self.changer_page("dashboard")
        ).pack(pady=(0, 20))

    # ==================================
    # ERREUR FATALE
    # ==================================

    def afficher_erreur_fatale(self, titre, erreur):

        traceback.print_exc()

        messagebox.showerror(
            titre,
            f"{erreur}\n\nConsulte la console pour les détails."
        )

    # ==================================
    # DECONNEXION
    # ==================================

    def deconnexion(self):

        confirmation = messagebox.askyesno(
            "Déconnexion",
            "Voulez-vous vraiment vous déconnecter ?"
        )

        if not confirmation:
            return

        self.utilisateur_connecte = None
        self.role = None
        self.page_actuelle = None
        self.vue_actuelle = None

        self.afficher_connexion()


# ======================================
# LANCEMENT
# ======================================

if __name__ == "__main__":

    try:

        app = Application()
        app.mainloop()

    except Exception:

        traceback.print_exc()
