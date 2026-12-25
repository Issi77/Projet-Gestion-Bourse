
import customtkinter as ctk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from controllers.statistique_controller import StatistiqueController


class StatistiqueView(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = StatistiqueController()
        self.chargement = False

        self.creer_interface()
        self.charger_statistiques()

    # INTERFACE PRINCIPALE

    def creer_interface(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # HEADER

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(15, 10)
        )

        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header,
            text="Statistiques générales",
            font=("Arial", 26, "bold"),
            text_color="#F8FAFC"
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkLabel(
            header,
            text="Suivi et analyse des activités de gestion des bourses",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(4, 0)
        )

        self.bouton_actualiser = ctk.CTkButton(
            header,
            text="⟳  Actualiser",
            width=135,
            height=38,
            corner_radius=10,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 12, "bold"),
            command=self.actualiser
        )
        self.bouton_actualiser.grid(
            row=0,
            column=1,
            rowspan=2,
            padx=(15, 0)
        )

        # ZONE DEFILANTE

        self.zone = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#334155",
            scrollbar_button_hover_color="#475569"
        )
        self.zone.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=15,
            pady=5
        )

        self.zone.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.creer_cartes()
        self.creer_graphiques()
        self.creer_tableaux()

    # CARTES STATISTIQUES

    def creer_cartes(self):

        self.cartes = {}

        indicateurs = [
            ("total_etudiants", "Étudiants", "👨‍🎓", "#3B82F6"),
            ("total_organismes", "Organismes", "🏢", "#8B5CF6"),
            ("total_bourses", "Total bourses", "🎓", "#06B6D4"),

            ("bourses_actives", "Bourses actives", "✓", "#10B981"),
            ("bourses_suspendues", "Bourses suspendues", "Ⅱ", "#F59E0B"),
            ("montant_mensuel_actif", "Montant mensuel actif", "FCFA", "#EF4444"),

            ("total_dossiers", "Total dossiers", "📁", "#6366F1"),
            ("dossiers_attente", "En attente", "◷", "#F59E0B"),
            ("dossiers_valides", "Dossiers validés", "✓", "#10B981"),

            ("dossiers_rejetes", "Dossiers rejetés", "✕", "#EF4444"),
            ("total_paiements", "Paiements effectués", "💳", "#0EA5E9"),
            ("montant_total_paye", "Montant total payé", "FCFA", "#A855F7")
        ]

        for index, (cle, titre, symbole, couleur) in enumerate(indicateurs):

            ligne = index // 3
            colonne = index % 3

            carte = ctk.CTkFrame(
                self.zone,
                fg_color="#1E293B",
                corner_radius=14,
                height=120,
                border_width=1,
                border_color="#29374B"
            )

            carte.grid(
                row=ligne,
                column=colonne,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            carte.grid_propagate(False)

            carte.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                carte,
                text=titre,
                font=("Arial", 13),
                text_color="#94A3B8"
            ).grid(
                row=0,
                column=0,
                sticky="w",
                padx=15,
                pady=(15, 5)
            )

            valeur = ctk.CTkLabel(
                carte,
                text="0",
                font=("Arial", 23, "bold"),
                text_color=couleur
            )

            valeur.grid(
                row=1,
                column=0,
                sticky="w",
                padx=15
            )

            ctk.CTkLabel(
                carte,
                text=symbole,
                font=("Arial", 13, "bold"),
                text_color=couleur
            ).grid(
                row=1,
                column=1,
                padx=15
            )

            self.cartes[cle] = valeur

    # GRAPHIQUES

    def creer_graphiques(self):

        self.zone_graphique = ctk.CTkFrame(
            self.zone,
            fg_color="transparent"
        )

        self.zone_graphique.grid(
            row=4,
            column=0,
            columnspan=3,
            sticky="ew",
            padx=5,
            pady=15
        )

        self.zone_graphique.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        # GRAPHIQUE PAIEMENTS

        self.fig_paiements = Figure(
            figsize=(6, 3.5),
            dpi=90,
            facecolor="#1E293B"
        )

        self.ax_paiements = self.fig_paiements.add_subplot(111)

        self.canvas_paiements = FigureCanvasTkAgg(
            self.fig_paiements,
            master=self.zone_graphique
        )

        self.canvas_paiements.get_tk_widget().grid(
            row=0,
            column=0,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        # GRAPHIQUE ORGANISMES

        self.fig_organismes = Figure(
            figsize=(6, 3.5),
            dpi=90,
            facecolor="#1E293B"
        )

        self.ax_organismes = self.fig_organismes.add_subplot(111)

        self.canvas_organismes = FigureCanvasTkAgg(
            self.fig_organismes,
            master=self.zone_graphique
        )

        self.canvas_organismes.get_tk_widget().grid(
            row=0,
            column=1,
            padx=8,
            pady=8,
            sticky="nsew"
        )

    # TABLEAUX

    def creer_tableaux(self):

        self.zone_tableaux = ctk.CTkFrame(
            self.zone,
            fg_color="#1E293B",
            corner_radius=15,
            border_width=1,
            border_color="#29374B"
        )

        self.zone_tableaux.grid(
            row=5,
            column=0,
            columnspan=3,
            sticky="ew",
            padx=8,
            pady=10
        )

        self.zone_tableaux.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        ctk.CTkLabel(
            self.zone_tableaux,
            text="Étudiants par filière",
            font=("Arial", 16, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=15,
            sticky="w"
        )

        self.table_filiere = self.creer_treeview(
            self.zone_tableaux,
            ["Filière", "Nombre"],
            [220, 100]
        )

        self.table_filiere.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 15),
            sticky="ew"
        )

        ctk.CTkLabel(
            self.zone_tableaux,
            text="Bourses par organisme",
            font=("Arial", 16, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=1,
            padx=15,
            pady=15,
            sticky="w"
        )

        self.table_organisme = self.creer_treeview(
            self.zone_tableaux,
            ["Organisme", "Nombre"],
            [220, 100]
        )

        self.table_organisme.grid(
            row=1,
            column=1,
            padx=15,
            pady=(0, 15),
            sticky="ew"
        )

        self.info = ctk.CTkLabel(
            self.zone,
            text="",
            font=("Arial", 13),
            text_color="#94A3B8"
        )

        self.info.grid(
            row=6,
            column=0,
            columnspan=3,
            pady=20
        )

    # STYLE DES TABLEAUX

    def creer_treeview(self, parent, colonnes, largeurs):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Stats.Treeview",
            background="#0F172A",
            foreground="#E2E8F0",
            fieldbackground="#0F172A",
            rowheight=34,
            borderwidth=0,
            font=("Arial", 10)
        )

        style.configure(
            "Stats.Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 11, "bold"),
            relief="flat"
        )

        style.map(
            "Stats.Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

        tableau = ttk.Treeview(
            parent,
            columns=colonnes,
            show="headings",
            height=5,
            style="Stats.Treeview"
        )

        for colonne, largeur in zip(colonnes, largeurs):

            tableau.heading(
                colonne,
                text=colonne
            )

            tableau.column(
                colonne,
                width=largeur,
                anchor="center"
            )

        return tableau

    # ACTUALISATION

    def actualiser(self):

        if self.chargement:
            return

        self.chargement = True

        self.bouton_actualiser.configure(
            text="Chargement...",
            state="disabled"
        )

        self.after(100, self.charger_statistiques)

    def charger_statistiques(self):

        try:

            donnees = self.controller.obtenir_statistiques()

            if not donnees:
                return

            # CARTES

            for cle, widget in self.cartes.items():

                valeur = donnees.get(cle, 0)

                if "montant" in cle:
                    texte = f"{valeur:,.0f} FCFA".replace(",", " ")
                else:
                    texte = str(valeur)

                widget.configure(text=texte)

            # GRAPHIQUE PAIEMENTS

            self.ax_paiements.clear()

            paiements = donnees.get("paiements_par_mois", [])

            mois = [str(p[0]) for p in paiements]
            montants = [p[1] for p in paiements]

            self.ax_paiements.set_facecolor("#1E293B")

            if mois:

                self.ax_paiements.bar(
                    mois,
                    montants,
                    color="#3B82F6",
                    width=0.55
                )

            else:

                self.ax_paiements.text(
                    0.5, 0.5,
                    "Aucun paiement enregistré",
                    ha="center",
                    va="center",
                    color="white",
                    transform=self.ax_paiements.transAxes
                )

            self.ax_paiements.set_title(
                "Paiements par mois",
                color="white",
                fontsize=13,
                fontweight="bold",
                pad=15
            )

            self.ax_paiements.tick_params(
                axis="x",
                colors="#CBD5E1",
                rotation=30
            )

            self.ax_paiements.tick_params(
                axis="y",
                colors="#CBD5E1"
            )

            self.ax_paiements.grid(
                axis="y",
                color="#475569",
                alpha=0.25
            )

            for bordure in self.ax_paiements.spines.values():
                bordure.set_visible(False)

            self.fig_paiements.tight_layout()
            self.canvas_paiements.draw_idle()

            # GRAPHIQUE ORGANISMES

            self.ax_organismes.clear()

            organismes = donnees.get("bourses_par_organisme", [])

            noms = [str(o[0]) for o in organismes]
            nombres = [o[1] for o in organismes]

            self.ax_organismes.set_facecolor("#1E293B")

            if organismes and sum(nombres) > 0:

                self.ax_organismes.pie(
                    nombres,
                    labels=noms,
                    autopct="%1.1f%%",
                    startangle=90,
                    textprops={
                        "color": "white",
                        "fontsize": 9
                    }
                )

            else:

                self.ax_organismes.text(
                    0.5, 0.5,
                    "Aucune bourse attribuée",
                    ha="center",
                    va="center",
                    color="white",
                    transform=self.ax_organismes.transAxes
                )

            self.ax_organismes.set_title(
                "Répartition des bourses",
                color="white",
                fontsize=13,
                fontweight="bold",
                pad=15
            )

            self.fig_organismes.tight_layout()
            self.canvas_organismes.draw_idle()

            # TABLEAUX

            for tableau in [
                self.table_filiere,
                self.table_organisme
            ]:

                for element in tableau.get_children():
                    tableau.delete(element)

            for filiere, nombre in donnees.get("etudiants_par_filiere", []):

                self.table_filiere.insert(
                    "",
                    "end",
                    values=(filiere, nombre)
                )

            for organisme, nombre in donnees.get("bourses_par_organisme", []):

                self.table_organisme.insert(
                    "",
                    "end",
                    values=(organisme, nombre)
                )

            # INFORMATIONS

            moyenne = donnees.get("moyenne_generale", 0)
            actions = donnees.get("total_actions", 0)

            self.info.configure(
                text=(
                    f"Moyenne générale : {moyenne:.2f}/20"
                    f"       •       Actions enregistrées : {actions}"
                )
            )

        except Exception as erreur:

            print("Erreur statistiques :", erreur)

        finally:

            self.chargement = False

            self.bouton_actualiser.configure(
                text="⟳  Actualiser",
                state="normal"
            )
