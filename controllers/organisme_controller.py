
from database.db_connection import Database


class OrganismeController:

    def ajouter(self, nom, adresse, telephone, email, seuil_moyenne):

        db = Database()

        try:
            db.cursor.execute("""
                INSERT INTO organismes
                (nom, adresse, telephone, email, seuil_moyenne)
                VALUES (?, ?, ?, ?, ?)
            """, (
                nom,
                adresse,
                telephone,
                email,
                seuil_moyenne
            ))

            db.conn.commit()
            return True

        except Exception as e:
            print("Erreur lors de l'ajout :", e)
            return False

        finally:
            db.fermer()

    def afficher_tous(self):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT id, nom, adresse, telephone, email, seuil_moyenne
                FROM organismes
                ORDER BY id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    def modifier(self, organisme_id, nom, adresse, telephone, email, seuil_moyenne):

        db = Database()

        try:
            db.cursor.execute("""
                UPDATE organismes
                SET nom = ?,
                    adresse = ?,
                    telephone = ?,
                    email = ?,
                    seuil_moyenne = ?
                WHERE id = ?
            """, (
                nom,
                adresse,
                telephone,
                email,
                seuil_moyenne,
                organisme_id
            ))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except Exception as e:
            print("Erreur lors de la modification :", e)
            return False

        finally:
            db.fermer()

    def supprimer(self, organisme_id):

        db = Database()

        try:
            db.cursor.execute("""
                DELETE FROM organismes
                WHERE id = ?
            """, (organisme_id,))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except Exception as e:
            print("Erreur lors de la suppression :", e)
            return False

        finally:
            db.fermer()
