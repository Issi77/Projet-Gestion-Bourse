from controllers.bourse_controller import BourseController
from models.bourse import Bourse

controller = BourseController()

etudiants = controller.afficher_etudiants()
organismes = controller.afficher_organismes()

if etudiants and organismes:
    etudiant_id = etudiants[0][0]
    organisme_id = organismes[0][0]

    bourse = Bourse(
        etudiant_id,
        organisme_id,
        "Bien",
        75000,
        "2026-12-22",
        "2027-12-22"
    )

    resultat = controller.ajouter(bourse)

    if resultat:
        print("Bourse ajoutée avec succès !")
    else:
        print("Échec de l'ajout.")
else:
    print("Ajoute d'abord un étudiant et un organisme.")