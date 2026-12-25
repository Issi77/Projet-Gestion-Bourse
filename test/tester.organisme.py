
from controllers.organisme_controller import OrganismeController

controller = OrganismeController()

resultat = controller.ajouter(
    "ANAB",
    "Niamey, Niger",
    "20000000",
    "contact@anab.ne",
    12.0
)

if resultat:
    print("Organisme ajouté avec succès !")
else:
    print("Échec de l'ajout.")

print("\nListe des organismes :")

organismes = controller.afficher_tous()

for organisme in organismes:
    print(organisme)
