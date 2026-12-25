
import sqlite3
from database.db_connection import Database


class PaiementController:

    # Ajouter un paiement
    def ajouter(self, paiement):

        db = Database()

        try:
            db.cursor.execute("""
                INSERT INTO paiements (
                    bourse_id,
                    mois,
                    montant_paye,
                    date_paiement,
                    observation
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                paiement.bourse_id,
                paiement.mois,
                paiement.montant_paye,
                paiement.date_paiement,
                paiement.observation
            ))

            db.conn.commit()
            return True

        except sqlite3.IntegrityError as e:
            db.conn.rollback()
            print("Erreur : paiement déjà existant ou données invalides.", e)
            return False

        except Exception as e:
            db.conn.rollback()
            print("Erreur ajout paiement :", e)
            return False

        finally:
            db.fermer()

    # Afficher tous les paiements
    def afficher_tous(self):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT
                    p.id,
                    e.matricule,
                    e.nom,
                    e.prenom,
                    o.nom,
                    p.mois,
                    p.montant_paye,
                    p.date_paiement,
                    p.observation
                FROM paiements p
                JOIN bourses b ON p.bourse_id = b.id
                JOIN etudiants e ON b.etudiant_id = e.id
                JOIN organismes o ON b.organisme_id = o.id
                ORDER BY p.id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # Modifier un paiement
    def modifier(self, paiement_id, paiement):

        db = Database()

        try:
            db.cursor.execute("""
                UPDATE paiements
                SET
                    bourse_id = ?,
                    mois = ?,
                    montant_paye = ?,
                    date_paiement = ?,
                    observation = ?
                WHERE id = ?
            """, (
                paiement.bourse_id,
                paiement.mois,
                paiement.montant_paye,
                paiement.date_paiement,
                paiement.observation,
                paiement_id
            ))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except sqlite3.IntegrityError as e:
            db.conn.rollback()
            print("Erreur modification paiement :", e)
            return False

        except Exception as e:
            db.conn.rollback()
            print("Erreur modification paiement :", e)
            return False

        finally:
            db.fermer()

    # Supprimer un paiement
    def supprimer(self, paiement_id):

        db = Database()

        try:
            db.cursor.execute("""
                DELETE FROM paiements
                WHERE id = ?
            """, (paiement_id,))

            db.conn.commit()
            return db.cursor.rowcount > 0

        except Exception as e:
            db.conn.rollback()
            print("Erreur suppression paiement :", e)
            return False

        finally:
            db.fermer()

    # Récupérer les bourses actives
    def afficher_bourses(self):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT
                    b.id,
                    e.matricule,
                    e.nom,
                    e.prenom,
                    o.nom,
                    b.montant_mensuel,
                    b.statut
                FROM bourses b
                JOIN etudiants e ON b.etudiant_id = e.id
                JOIN organismes o ON b.organisme_id = o.id
                WHERE b.statut = 'Active'
                ORDER BY b.id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # Récupérer les bourses pour la vue
    def recuperer_bourses(self):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT
                    b.id,
                    e.matricule,
                    e.nom,
                    e.prenom
                FROM bourses b
                JOIN etudiants e ON b.etudiant_id = e.id
                WHERE b.statut = 'Active'
                ORDER BY b.id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # Récupérer l'identifiant de la bourse d'un paiement
    def recuperer_bourse_id(self, paiement_id):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT bourse_id
                FROM paiements
                WHERE id = ?
            """, (paiement_id,))

            resultat = db.cursor.fetchone()

            return resultat[0] if resultat else None

        finally:
            db.fermer()

    # Statistiques des paiements
    def statistiques(self):

        db = Database()

        try:
            db.cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(montant_paye), 0),
                    COUNT(DISTINCT bourse_id)
                FROM paiements
            """)

            return db.cursor.fetchone()

        finally:
            db.fermer()
