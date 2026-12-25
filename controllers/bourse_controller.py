
from database.db_connection import Database


class BourseController:

    # AJOUTER UNE BOURSE
    def ajouter(self, bourse):

        db = Database()

        try:

            db.cursor.execute("""
                INSERT INTO bourses (
                    etudiant_id,
                    organisme_id,
                    mention_attribution,
                    montant_mensuel,
                    date_debut,
                    date_fin,
                    statut
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                bourse.etudiant_id,
                bourse.organisme_id,
                bourse.mention_attribution,
                bourse.montant_mensuel,
                bourse.date_debut,
                bourse.date_fin,
                bourse.statut
            ))

            db.conn.commit()

            return True

        except Exception as e:

            print("Erreur ajout bourse :", e)
            db.conn.rollback()

            return False

        finally:
            db.fermer()

    # AFFICHER TOUTES LES BOURSES
    def afficher_tous(self):

        db = Database()

        try:

            db.cursor.execute("""
                SELECT
                    b.id,
                    e.matricule,
                    e.nom,
                    e.prenom,
                    o.nom,
                    b.mention_attribution,
                    b.montant_mensuel,
                    b.date_debut,
                    b.date_fin,
                    b.statut

                FROM bourses b

                JOIN etudiants e
                    ON b.etudiant_id = e.id

                JOIN organismes o
                    ON b.organisme_id = o.id

                ORDER BY b.id DESC
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # MODIFIER UNE BOURSE
    def modifier(self, bourse_id, bourse):

        db = Database()

        try:

            db.cursor.execute("""
                UPDATE bourses
                SET
                    etudiant_id = ?,
                    organisme_id = ?,
                    mention_attribution = ?,
                    montant_mensuel = ?,
                    date_debut = ?,
                    date_fin = ?,
                    statut = ?

                WHERE id = ?
            """, (
                bourse.etudiant_id,
                bourse.organisme_id,
                bourse.mention_attribution,
                bourse.montant_mensuel,
                bourse.date_debut,
                bourse.date_fin,
                bourse.statut,
                bourse_id
            ))

            db.conn.commit()

            return db.cursor.rowcount > 0

        except Exception as e:

            print("Erreur modification bourse :", e)
            db.conn.rollback()

            return False

        finally:
            db.fermer()

    # MODIFIER LE STATUT
    def modifier_statut(self, bourse_id, statut):

        db = Database()

        try:

            db.cursor.execute("""
                UPDATE bourses
                SET statut = ?
                WHERE id = ?
            """, (statut, bourse_id))

            db.conn.commit()

            return db.cursor.rowcount > 0

        except Exception as e:

            print("Erreur statut bourse :", e)
            db.conn.rollback()

            return False

        finally:
            db.fermer()

    # SUPPRIMER UNE BOURSE
    def supprimer(self, bourse_id):

        db = Database()

        try:

            db.cursor.execute("""
                DELETE FROM bourses
                WHERE id = ?
            """, (bourse_id,))

            db.conn.commit()

            return db.cursor.rowcount > 0

        except Exception as e:

            print("Erreur suppression bourse :", e)
            db.conn.rollback()

            return False

        finally:
            db.fermer()

    # RECUPERER LES ETUDIANTS
    def afficher_etudiants(self):

        db = Database()

        try:

            db.cursor.execute("""
                SELECT id, matricule, nom, prenom, moyenne, mention
                FROM etudiants
                ORDER BY nom
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # RECUPERER LES ORGANISMES
    def afficher_organismes(self):

        db = Database()

        try:

            db.cursor.execute("""
                SELECT id, nom
                FROM organismes
                ORDER BY nom
            """)

            return db.cursor.fetchall()

        finally:
            db.fermer()

    # STATISTIQUES
    def statistiques(self):

        db = Database()

        try:

            db.cursor.execute("""
                SELECT
                    COUNT(*),
                    SUM(CASE WHEN statut = 'Active' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN statut = 'Suspendue' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN statut = 'Terminée' THEN 1 ELSE 0 END),
                    COALESCE(SUM(
                        CASE WHEN statut = 'Active'
                        THEN montant_mensuel ELSE 0 END
                    ), 0)

                FROM bourses
            """)

            resultat = db.cursor.fetchone()

            return resultat

        finally:
            db.fermer()
