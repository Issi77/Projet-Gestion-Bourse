
import sqlite3
import csv
import os

from pathlib import Path
from datetime import date, timedelta, datetime


class AutomatisationService:

    def __init__(self):

        self.base = Path(__file__).resolve().parents[1]

        self.chemin_db = self.base / "database" / "gestion_bourse.db"
        self.dossier_exports = self.base / "exports"

        self.dossier_exports.mkdir(exist_ok=True)

        self.conn = sqlite3.connect(self.chemin_db)
        self.conn.row_factory = sqlite3.Row

        self.creer_tables_automatisation()

    def creer_tables_automatisation(self):

        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS historique_automatisations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                description TEXT,
                date_action TEXT NOT NULL
            )
        """)

        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS executions_mensuelles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                periode TEXT NOT NULL UNIQUE,
                date_generation TEXT NOT NULL
            )
        """)

        self.conn.commit()

    def colonnes(self, table):

        resultat = self.conn.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()

        return [ligne["name"] for ligne in resultat]

    def trouver_colonne(self, colonnes, choix):

        for nom in choix:
            if nom in colonnes:
                return nom

        return None

    def enregistrer_historique(self, action, description):

        self.conn.execute("""
            INSERT INTO historique_automatisations
            (action, description, date_action)
            VALUES (?, ?, ?)
        """, (
            action,
            description,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        self.conn.commit()

    # =========================================
    # RAPPORT DES PAIEMENTS
    # =========================================

    def generer_paiements(self, periode=None):

        if periode is None:
            periode = date.today().strftime("%Y-%m")

        colonnes_bourses = self.colonnes("bourses")
        colonnes_etudiants = self.colonnes("etudiants")

        montant = self.trouver_colonne(
            colonnes_bourses,
            ["montant", "montant_bourse"]
        )

        statut = self.trouver_colonne(
            colonnes_bourses,
            ["statut"]
        )

        etudiant_id = self.trouver_colonne(
            colonnes_bourses,
            ["etudiant_id"]
        )

        matricule = self.trouver_colonne(
            colonnes_etudiants,
            ["matricule"]
        )

        nom = self.trouver_colonne(
            colonnes_etudiants,
            ["nom"]
        )

        prenom = self.trouver_colonne(
            colonnes_etudiants,
            ["prenom"]
        )

        if not all([montant, statut, etudiant_id, nom, prenom]):
            raise Exception(
                "Certaines colonnes nécessaires sont absentes."
            )

        sql = f"""
            SELECT
                b.id AS bourse_id,
                e.{matricule if matricule else 'id'} AS matricule,
                e.{nom} AS nom,
                e.{prenom} AS prenom,
                b.{montant} AS montant

            FROM bourses b

            INNER JOIN etudiants e
                ON e.id = b.{etudiant_id}

            WHERE LOWER(b.{statut}) IN ('active', 'actif')
            AND NOT EXISTS (
                SELECT 1
                FROM paiements p
                WHERE p.bourse_id = b.id
                AND p.mois = ?
            )

            ORDER BY e.{nom}, e.{prenom}
        """

        resultats = self.conn.execute(
            sql, (periode,)
        ).fetchall()

        chemin = self.dossier_exports / (
            f"paiements_{periode}.csv"
        )

        with open(
            chemin,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as fichier:

            writer = csv.writer(fichier, delimiter=";")

            writer.writerow([
                "ID Bourse",
                "Matricule",
                "Nom",
                "Prenom",
                "Mois",
                "Montant FCFA",
                "Statut"
            ])

            for ligne in resultats:

                writer.writerow([
                    ligne["bourse_id"],
                    ligne["matricule"],
                    ligne["nom"],
                    ligne["prenom"],
                    periode,
                    ligne["montant"],
                    "A PAYER"
                ])

        self.enregistrer_historique(
            "EXPORT PAIEMENTS",
            f"{len(resultats)} paiements à effectuer pour {periode}"
        )

        return str(chemin), len(resultats)

    # =========================================
    # BOURSES EN FIN DE VALIDITE
    # =========================================

    def generer_fins_bourses(self):

        colonnes = self.colonnes("bourses")
        colonnes_etudiants = self.colonnes("etudiants")

        date_fin = self.trouver_colonne(
            colonnes,
            ["date_fin", "date_expiration", "date_fin_validite"]
        )

        if not date_fin:
            raise Exception(
                "La table bourses ne contient pas de date de fin. "
                "Ajoute une colonne date_fin."
            )

        nom = self.trouver_colonne(
            colonnes_etudiants,
            ["nom"]
        )

        prenom = self.trouver_colonne(
            colonnes_etudiants,
            ["prenom"]
        )

        etudiant_id = self.trouver_colonne(
            colonnes,
            ["etudiant_id"]
        )

        aujourd_hui = date.today()
        limite = aujourd_hui + timedelta(days=30)

        sql = f"""
            SELECT
                b.id AS bourse_id,
                e.{nom} AS nom,
                e.{prenom} AS prenom,
                b.{date_fin} AS date_fin

            FROM bourses b

            INNER JOIN etudiants e
                ON e.id = b.{etudiant_id}

            WHERE DATE(b.{date_fin}) BETWEEN ? AND ?

            ORDER BY DATE(b.{date_fin})
        """

        resultats = self.conn.execute(
            sql,
            (
                aujourd_hui.isoformat(),
                limite.isoformat()
            )
        ).fetchall()

        chemin = self.dossier_exports / "bourses_en_fin.csv"

        with open(
            chemin,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as fichier:

            writer = csv.writer(fichier, delimiter=";")

            writer.writerow([
                "ID Bourse",
                "Nom",
                "Prenom",
                "Date de fin",
                "Jours restants"
            ])

            for ligne in resultats:

                fin = date.fromisoformat(
                    ligne["date_fin"][:10]
                )

                jours = (fin - aujourd_hui).days

                writer.writerow([
                    ligne["bourse_id"],
                    ligne["nom"],
                    ligne["prenom"],
                    ligne["date_fin"],
                    jours
                ])

        self.enregistrer_historique(
            "EXPORT FIN DE BOURSES",
            f"{len(resultats)} bourses arrivent à leur terme"
        )

        return str(chemin), len(resultats)

    # =========================================
    # AUTOMATISATION MENSUELLE
    # =========================================

    def executer_automatisation_mensuelle(self):

        periode = date.today().strftime("%Y-%m")

        deja_execute = self.conn.execute("""
            SELECT id
            FROM executions_mensuelles
            WHERE periode = ?
        """, (periode,)).fetchone()

        if deja_execute:
            return False, "Les rapports de ce mois ont déjà été générés."

        chemin_paiements, nombre_paiements = (
            self.generer_paiements(periode)
        )

        chemin_fins, nombre_fins = (
            self.generer_fins_bourses()
        )

        self.conn.execute("""
            INSERT INTO executions_mensuelles
            (periode, date_generation)
            VALUES (?, ?)
        """, (
            periode,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        self.conn.commit()

        return True, {
            "paiements": chemin_paiements,
            "nombre_paiements": nombre_paiements,
            "fins_bourses": chemin_fins,
            "nombre_fins": nombre_fins
        }

    def afficher_historique(self):

        return self.conn.execute("""
            SELECT *
            FROM historique_automatisations
            ORDER BY id DESC
        """).fetchall()

    def fermer(self):

        self.conn.close()
