
class Bourse:

    def __init__(
        self,
        etudiant_id,
        organisme_id,
        mention_attribution,
        montant_mensuel,
        date_debut,
        date_fin,
        statut="Active"
    ):

        self.etudiant_id = etudiant_id
        self.organisme_id = organisme_id
        self.mention_attribution = mention_attribution
        self.montant_mensuel = montant_mensuel
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.statut = statut
