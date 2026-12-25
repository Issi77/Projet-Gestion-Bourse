
class Paiement:

    def __init__(
        self,
        bourse_id,
        mois,
        montant_paye,
        date_paiement,
        observation=""
    ):

        self.bourse_id = bourse_id
        self.mois = mois
        self.montant_paye = montant_paye
        self.date_paiement = date_paiement
        self.observation = observation
