
from database.db_connection import Database


class StatistiqueController:

    def obtenir_statistiques(self):

        db = Database()

        try:
            cursor = db.cursor

            statistiques = {}

            # 1. Nombre total d'étudiants
            cursor.execute("""
                SELECT COUNT(*) FROM etudiants
            """)
            statistiques["total_etudiants"] = cursor.fetchone()[0]

            # 2. Nombre total d'organismes
            cursor.execute("""
                SELECT COUNT(*) FROM organismes
            """)
            statistiques["total_organismes"] = cursor.fetchone()[0]

            # 3. Statistiques des bourses
            cursor.execute("""
                SELECT
                    COUNT(*),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'active' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'suspendue' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'terminée' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'active'
                        THEN montant_mensuel ELSE 0 END)
                FROM bourses
            """)

            resultat = cursor.fetchone()

            statistiques["total_bourses"] = resultat[0] or 0
            statistiques["bourses_actives"] = resultat[1] or 0
            statistiques["bourses_suspendues"] = resultat[2] or 0
            statistiques["bourses_terminees"] = resultat[3] or 0
            statistiques["montant_mensuel_actif"] = resultat[4] or 0

            # 4. Statistiques des dossiers
            cursor.execute("""
                SELECT
                    COUNT(*),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'en attente' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'validé' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN LOWER(TRIM(statut)) = 'rejeté' THEN 1 ELSE 0 END)
                FROM dossiers
            """)

            resultat = cursor.fetchone()

            statistiques["total_dossiers"] = resultat[0] or 0
            statistiques["dossiers_attente"] = resultat[1] or 0
            statistiques["dossiers_valides"] = resultat[2] or 0
            statistiques["dossiers_rejetes"] = resultat[3] or 0

            # 5. Statistiques des paiements
            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(montant_paye), 0)
                FROM paiements
            """)

            resultat = cursor.fetchone()

            statistiques["total_paiements"] = resultat[0] or 0
            statistiques["montant_total_paye"] = resultat[1] or 0

            # 6. Montant payé par mois
            cursor.execute("""
                SELECT
                    mois,
                    SUM(montant_paye)
                FROM paiements
                GROUP BY mois
                ORDER BY mois
            """)

            statistiques["paiements_par_mois"] = cursor.fetchall()

            # 7. Nombre de bourses par organisme
            cursor.execute("""
                SELECT
                    o.nom,
                    COUNT(b.id)
                FROM organismes o
                LEFT JOIN bourses b ON b.organisme_id = o.id
                GROUP BY o.id, o.nom
                ORDER BY COUNT(b.id) DESC
            """)

            statistiques["bourses_par_organisme"] = cursor.fetchall()

            # 8. Nombre d'étudiants par filière
            cursor.execute("""
                SELECT
                    COALESCE(NULLIF(TRIM(filiere), ''), 'Non renseignée'),
                    COUNT(*)
                FROM etudiants
                GROUP BY COALESCE(NULLIF(TRIM(filiere), ''), 'Non renseignée')
                ORDER BY COUNT(*) DESC
            """)

            statistiques["etudiants_par_filiere"] = cursor.fetchall()

            # 9. Moyenne générale des étudiants
            cursor.execute("""
                SELECT COALESCE(AVG(moyenne), 0)
                FROM etudiants
            """)

            statistiques["moyenne_generale"] = cursor.fetchone()[0]

            # 10. Nombre d'actions enregistrées
            cursor.execute("""
                SELECT COUNT(*) FROM historique
            """)

            statistiques["total_actions"] = cursor.fetchone()[0]

            return statistiques

        finally:
            db.fermer()
