
from database.db_connection import Database
from models.utilisateur import Utilisateur


# CREATION DES TABLES

db = Database()
db.creer_tables()
db.fermer()


# CREATION DU COMPTE ADMINISTRATEUR

admin = Utilisateur(
    nom_utilisateur="admin",
    mot_de_passe="Admin@123",
    role="Administrateur"
)

if admin.ajouter():

    print("Compte administrateur créé avec succès.")

else:

    print("Ce compte existe déjà.")


# VERIFICATION DU COMPTE

utilisateur = Utilisateur.rechercher("admin")

if utilisateur:

    print("Utilisateur :", utilisateur[1])
    print("Rôle :", utilisateur[3])

    if Utilisateur.verifier_mot_de_passe(
        "Admin@123",
        utilisateur[2]
    ):

        print("Mot de passe valide.")

    else:

        print("Mot de passe invalide.")

else:

    print("Compte administrateur introuvable.")

# TEST DE CONNEXION

utilisateur = Utilisateur.rechercher("admin")

if utilisateur:

    mot_de_passe = "Admin@123"

    if Utilisateur.verifier_mot_de_passe(
        mot_de_passe,
        utilisateur[2]
    ):

        print("Connexion réussie !")
        print("Nom :", utilisateur[1])
        print("Rôle :", utilisateur[3])

    else:

        print("Mot de passe incorrect.")

else:

    print("Utilisateur introuvable.")