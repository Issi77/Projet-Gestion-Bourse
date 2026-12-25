
import customtkinter as ctk

from tkinter import ttk, messagebox
from services.automatisation_service import AutomatisationService


class AutomatisationViews(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.creer_interface()
        self.charger_historique()

    def creer_interface(self):

        titre = ctk.CTkLabel(
            self,
            text="AUTOMATISATION DES BOURSES",
            font=("Arial", 25, "bold"),
            text_color="white"
        )

        titre.pack(pady=(25, 5))

        description = ctk.CTkLabel(
            self,
            text="Gestion mensuelle des paiements et des échéances",
            font=("Arial", 13),
            text_color="#94A3B8"
        )

        description.pack(pady=5)

        conteneur = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=12
        )

        conteneur.pack(
            fill="x",
            padx=25,
            pady=25
        )

        ctk.CTkLabel(
            conteneur,
            text="Génération des rapports",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        ctk.CTkButton(
            conteneur,
            text="Générer les paiements du mois",
            height=40,
            fg_color="#2563EB",
            command=self.generer_paiements
        ).pack(pady=8, padx=20, fill="x")

        ctk.CTkButton(
            conteneur,
            text="Lister les bourses en fin de validité",
            height=40,
            fg_color="#D97706",
            command=self.generer_fins
        ).pack(pady=8, padx=20, fill="x")

        ctk.CTkButton(
            conteneur,
            text="Exécuter toute l'automatisation mensuelle",
            height=40,
            fg_color="#059669",
            command=self.executer_tout
        ).pack(pady=8, padx=20, fill="x")

        ctk.CTkLabel(
            self,
            text="Historique des automatisations",
            font=("Arial", 19, "bold")
        ).pack(pady=(10, 15))

        colonnes = (
            "id",
            "action",
            "description",
            "date_action"
        )

        self.table = ttk.Treeview(
            self,
            columns=colonnes,
            show="headings",
            height=10
        )

        self.table.heading("id", text="ID")
        self.table.heading("action", text="Action")
        self.table.heading("description", text="Description")
        self.table.heading("date_action", text="Date")

        self.table.column("id", width=50)
        self.table.column("action", width=180)
        self.table.column("description", width=400)
        self.table.column("date_action", width=160)

        self.table.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        self.table.tag_configure(
            "ligne",
            background="#1E293B",
            foreground="white"
        )

    def charger_historique(self):

        for ligne in self.table.get_children():
            self.table.delete(ligne)

        service = AutomatisationService()

        try:
            historique = service.afficher_historique()

            for ligne in historique:

                self.table.insert(
                    "",
                    "end",
                    values=(
                        ligne["id"],
                        ligne["action"],
                        ligne["description"],
                        ligne["date_action"]
                    ),
                    tags=("ligne",)
                )

        except Exception as erreur:
            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

        finally:
            service.fermer()

    def generer_paiements(self):

        service = AutomatisationService()

        try:
            chemin, nombre = service.generer_paiements()

            messagebox.showinfo(
                "Rapport généré",
                f"{nombre} paiement(s) à effectuer.\n\n"
                f"Fichier :\n{chemin}"
            )

            self.charger_historique()

        except Exception as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

        finally:
            service.fermer()

    def generer_fins(self):

        service = AutomatisationService()

        try:
            chemin, nombre = service.generer_fins_bourses()

            messagebox.showinfo(
                "Rapport généré",
                f"{nombre} bourse(s) en fin de validité.\n\n"
                f"Fichier :\n{chemin}"
            )

            self.charger_historique()

        except Exception as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

        finally:
            service.fermer()

    def executer_tout(self):

        service = AutomatisationService()

        try:

            succes, resultat = (
                service.executer_automatisation_mensuelle()
            )

            if not succes:

                messagebox.showinfo(
                    "Automatisation",
                    resultat
                )

                return

            messagebox.showinfo(
                "Automatisation terminée",
                f"Paiements à effectuer : "
                f"{resultat['nombre_paiements']}\n\n"
                f"Bourses en fin de validité : "
                f"{resultat['nombre_fins']}\n\n"
                f"Les deux fichiers CSV ont été générés."
            )

            self.charger_historique()

        except Exception as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

        finally:
            service.fermer()
