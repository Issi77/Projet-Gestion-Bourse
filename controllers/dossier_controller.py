from database.db_connection import Database

class DossierController:

    def ajouter(self, etudiant_id, organisme_id, date_depot, observation=""):
        db = Database()

        try:
            db.cursor.execute("""
                INSERT INTO dossiers(etudiant_id, organisme_id, date_depot, statut, observation)
                VALUES (?, ?, ?, ?, ?)
            """, (etudiant_id, organisme_id, date_depot, "En attente", observation))

            db.conn.commit()
            return True

        except Exception as e:
            print("Erreur lors de l ajout :", e)
            return False

        finally:
            db.fermer()

    def afficher_tous(self):
        db = Database()

        try:
            db.cursor.execute("""
                SELECT
                    dossiers.id,
                    etudiants.matricule,
                    etudiants.nom,
                    etudiants.prenom,
                    organismes.nom,
                    dossiers.date_depot,
                    dossiers.statut,
                    dossiers.observation
                FROM dossiers
                INNER JOIN etudiants
                    ON dossiers.etudiant_id = etudiants.id
                INNER JOIN organismes
                    ON dossiers.organisme_id = organismes.id
                ORDER BY dossiers.id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    def modifier_statut(self, dossier_id, nouveau_statut):

        db = Database()

        try:
            db.cursor.execute("""
                UPDATE dossiers
                SET statut = ?
                WHERE id = ?
            """, (nouveau_statut, dossier_id))

            db.conn.commit()

            return db.cursor.rowcount > 0

        finally:
            db.fermer()

    def supprimer(self, dossier_id):

        db = Database()

        try:
            db.cursor.execute("""
                DELETE FROM dossiers
                WHERE id = ?
            """, (dossier_id,))

            db.conn.commit()

            return db.cursor.rowcount > 0

        finally:
            db.fermer()
           