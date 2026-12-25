
from controllers.statistique_controller import StatistiqueController

controller = StatistiqueController()

resultats = controller.obtenir_statistiques()

for cle, valeur in resultats.items():
    print(f"{cle} : {valeur}")
