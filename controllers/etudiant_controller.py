
from database.db_connection import Database


class EtudiantController:

    def ajouter(self, etudiant):
        db = Database()

        try:
            mention = etudiant.calculer_mention()

            db.cursor.execute("""
                INSERT INTO etudiants
                (matricule, nom, prenom, filiere, niveau,
                 moyenne, mention, telephone, email)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                etudiant.matricule,
                etudiant.nom,
                etudiant.prenom,
                etudiant.filiere,
                etudiant.niveau,
                etudiant.moyenne,
                mention,
                etudiant.telephone,
                etudiant.email
            ))

            db.conn.commit()
            return True

        except Exception as erreur:
            print("Erreur :", erreur)
            return False

        finally:
            db.fermer()

    def afficher(self):
        db = Database()

        try:
            db.cursor.execute("""
                SELECT id, matricule, nom, prenom, filiere,
                       niveau, moyenne, mention, telephone, email
                FROM etudiants
                ORDER BY nom
            """)

            return db.cursor.fetchall()

        except Exception as erreur:
            print("Erreur :", erreur)
            return []

        finally:
            db.fermer()

    def modifier(self, identifiant, etudiant):
        db = Database()

        try:
            mention = etudiant.calculer_mention()

            db.cursor.execute("""
                UPDATE etudiants
                SET matricule = ?, nom = ?, prenom = ?, filiere = ?,
                    niveau = ?, moyenne = ?, mention = ?, telephone = ?, email = ?
                WHERE id = ?
            """, (
                etudiant.matricule,
                etudiant.nom,
                etudiant.prenom,
                etudiant.filiere,
                etudiant.niveau,
                etudiant.moyenne,
                mention,
                etudiant.telephone,
                etudiant.email,
                identifiant
            ))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except Exception as erreur:
            print("Erreur :", erreur)
            return False

        finally:
            db.fermer()

    def supprimer(self, identifiant):
        db = Database()

        try:
            db.cursor.execute("""
                DELETE FROM etudiants WHERE id = ?
            """, (identifiant,))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except Exception as erreur:
            print("Erreur :", erreur)
            return False

        finally:
            db.fermer()
