
from database.db_connection import Database


class DashboardController:

    def obtenir_statistiques(self):

        db = Database()

        try:

            db.cursor.execute("""
                SELECT COUNT(*) FROM etudiants
            """)
            total_etudiants = db.cursor.fetchone()[0]

            db.cursor.execute("""
                SELECT COUNT(*) FROM bourses
            """)
            total_bourses = db.cursor.fetchone()[0]

            db.cursor.execute("""
                SELECT COUNT(*) FROM dossiers
            """)
            total_dossiers = db.cursor.fetchone()[0]

            db.cursor.execute("""
                SELECT COUNT(*)
                FROM dossiers
                WHERE LOWER(TRIM(statut)) = 'en attente'
            """)
            dossiers_attente = db.cursor.fetchone()[0]

            db.cursor.execute("""
                SELECT COUNT(*)
                FROM dossiers
                WHERE LOWER(TRIM(statut)) IN ('validé', 'valide')
            """)
            dossiers_valides = db.cursor.fetchone()[0]

            db.cursor.execute("""
                SELECT COUNT(*)
                FROM dossiers
                WHERE LOWER(TRIM(statut)) IN ('rejeté', 'rejete')
            """)
            dossiers_rejetes = db.cursor.fetchone()[0]

            return {
                "etudiants": total_etudiants,
                "bourses": total_bourses,
                "dossiers": total_dossiers,
                "dossiers_attente": dossiers_attente,
                "dossiers_valides": dossiers_valides,
                "dossiers_rejetes": dossiers_rejetes
            }

        finally:
            db.fermer()
