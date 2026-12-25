
import customtkinter as ctk

from controllers.auth_controller import AuthController


class LoginView(ctk.CTkFrame):

    def __init__(self, parent, connexion_reussie):

        super().__init__(
            parent,
            fg_color="#0F172A",
            corner_radius=0
        )

        self.controller = AuthController()
        self.connexion_reussie = connexion_reussie

        self.pack(fill="both", expand=True)

        # CADRE PRINCIPAL

        cadre = ctk.CTkFrame(
            self,
            width=450,
            height=580,
            fg_color="#1E293B",
            corner_radius=20
        )

        cadre.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        cadre.pack_propagate(False)

        # LOGO

        logo = ctk.CTkLabel(
            cadre,
            text="🎓",
            font=("Arial", 55)
        )

        logo.pack(pady=(35, 5))

        # TITRE

        titre = ctk.CTkLabel(
            cadre,
            text="GESTION DES BOURSES",
            font=("Arial", 23, "bold"),
            text_color="#F8FAFC"
        )

        titre.pack(pady=5)

        # SOUS-TITRE

        sous_titre = ctk.CTkLabel(
            cadre,
            text="Connectez-vous à votre espace",
            font=("Arial", 13),
            text_color="#94A3B8"
        )

        sous_titre.pack(pady=(0, 30))

        # NOM UTILISATEUR

        ctk.CTkLabel(
            cadre,
            text="Nom d'utilisateur",
            font=("Arial", 13, "bold"),
            text_color="#E2E8F0"
        ).pack(
            anchor="w",
            padx=45,
            pady=(0, 7)
        )

        self.champ_utilisateur = ctk.CTkEntry(
            cadre,
            width=330,
            height=45,
            placeholder_text="Entrez votre nom d'utilisateur",
            corner_radius=10,
            fg_color="#0F172A",
            border_color="#334155"
        )

        self.champ_utilisateur.pack(pady=(0, 20))

        # MOT DE PASSE

        ctk.CTkLabel(
            cadre,
            text="Mot de passe",
            font=("Arial", 13, "bold"),
            text_color="#E2E8F0"
        ).pack(
            anchor="w",
            padx=45,
            pady=(0, 7)
        )

        self.champ_mot_de_passe = ctk.CTkEntry(
            cadre,
            width=330,
            height=45,
            placeholder_text="Entrez votre mot de passe",
            show="*",
            corner_radius=10,
            fg_color="#0F172A",
            border_color="#334155"
        )

        self.champ_mot_de_passe.pack(pady=(0, 12))

        # AFFICHER LE MOT DE PASSE

        self.afficher_mdp = ctk.BooleanVar(value=False)

        ctk.CTkCheckBox(
            cadre,
            text="Afficher le mot de passe",
            variable=self.afficher_mdp,
            command=self.changer_visibilite,
            font=("Arial", 11),
            text_color="#94A3B8",
            checkbox_width=18,
            checkbox_height=18
        ).pack(
            anchor="w",
            padx=45,
            pady=(0, 15)
        )

        # MESSAGE

        self.message_erreur = ctk.CTkLabel(
            cadre,
            text="",
            font=("Arial", 12),
            text_color="#F87171",
            wraplength=330
        )

        self.message_erreur.pack(pady=5)

        # BOUTON CONNEXION

        self.bouton_connexion = ctk.CTkButton(
            cadre,
            text="SE CONNECTER",
            width=330,
            height=45,
            corner_radius=10,
            font=("Arial", 14, "bold"),
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.se_connecter
        )

        self.bouton_connexion.pack(pady=10)

        # PIED DE PAGE

        ctk.CTkLabel(
            cadre,
            text="Gestion des Bourses © 2026",
            font=("Arial", 10),
            text_color="#64748B"
        ).pack(
            side="bottom",
            pady=20
        )

        # NAVIGATION CLAVIER

        self.champ_utilisateur.bind(
            "<Return>",
            lambda event: self.champ_mot_de_passe.focus()
        )

        self.champ_mot_de_passe.bind(
            "<Return>",
            lambda event: self.se_connecter()
        )

        self.champ_utilisateur.focus()

    # VISIBILITE DU MOT DE PASSE

    def changer_visibilite(self):

        if self.afficher_mdp.get():

            self.champ_mot_de_passe.configure(show="")

        else:

            self.champ_mot_de_passe.configure(show="*")

    # CONNEXION

    def se_connecter(self):

        print("\n========== CONNEXION ==========")

        nom_utilisateur = self.champ_utilisateur.get().strip()
        mot_de_passe = self.champ_mot_de_passe.get()

        print("Bouton de connexion cliqué")
        print("Utilisateur saisi :", nom_utilisateur)

        if not nom_utilisateur or not mot_de_passe:

            self.message_erreur.configure(
                text="Veuillez remplir tous les champs.",
                text_color="#F87171"
            )

            print("Champs vides")

            return

        try:

            succes, message, informations = self.controller.se_connecter(
                nom_utilisateur,
                mot_de_passe
            )

            print("Résultat :", succes)
            print("Message :", message)

            if succes:

                print("Authentification réussie")

                self.message_erreur.configure(
                    text=message,
                    text_color="#4ADE80"
                )

                self.bouton_connexion.configure(
                    state="disabled",
                    text="CONNEXION..."
                )

                self.update_idletasks()

                self.connexion_reussie(informations)

            else:

                print("Authentification refusée")

                self.message_erreur.configure(
                    text=message,
                    text_color="#F87171"
                )

                self.champ_mot_de_passe.delete(0, "end")
                self.champ_mot_de_passe.focus()

        except Exception as erreur:

            print("ERREUR DE CONNEXION :", erreur)

            self.message_erreur.configure(
                text="Une erreur est survenue pendant la connexion.",
                text_color="#F87171"
            )
