
from services.automatisation_service import AutomatisationService


def main():

    service = AutomatisationService()

    try:

        succes, resultat = (
            service.executer_automatisation_mensuelle()
        )

        if succes:

            print("AUTOMATISATION TERMINEE")

            print(
                "Paiements :",
                resultat["nombre_paiements"]
            )

            print(
                "Bourses en fin :",
                resultat["nombre_fins"]
            )

        else:

            print(resultat)

    except Exception as erreur:

        print("ERREUR :", erreur)

    finally:

        service.fermer()


if __name__ == "__main__":
    main()
