class Etudiant :

    def __init__(self,matricule,nom,prenom,filiere,niveau,moyenne,telephone,email):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.niveau = niveau
        self.moyenne= moyenne
        self.telephone = telephone
        self.email = email

    def calculer_mention(self):
        if self.moyenne < 10:
            return "Ajourné"

        elif self.moyenne < 12:
            return " Passable"

        elif self.moyenne < 14:
            return "Assez bien"

        elif self.moyenne < 16:
            return "Bien"

        elif self.moyenne < 18:
            return "Très bien"   

        else:
            return "Execllent"
