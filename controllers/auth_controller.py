
from models.utilisateur import Utilisateur


class AuthController:

    def se_connecter(self, nom_utilisateur, mot_de_passe):

        if not nom_utilisateur or not mot_de_passe:
            return False, "Veuillez remplir tous les champs.", None

        utilisateur = Utilisateur.rechercher(nom_utilisateur.strip())

        if utilisateur is None:
            return False, "Nom d'utilisateur ou mot de passe incorrect.", None

        mot_de_passe_stocke = utilisateur[2]

        if not Utilisateur.verifier_mot_de_passe(
            mot_de_passe,
            mot_de_passe_stocke
        ):
            return False, "Nom d'utilisateur ou mot de passe incorrect.", None

        informations = {
            "id": utilisateur[0],
            "nom_utilisateur": utilisateur[1],
            "role": utilisateur[3]
        }

        return True, "Connexion réussie.", informations
