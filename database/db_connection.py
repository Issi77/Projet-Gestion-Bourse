
import sqlite3
import os


class Database:

    def __init__(self):

        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "gestion_bourse.db")

        self.conn = sqlite3.connect(chemin)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.cursor = self.conn.cursor()

    def creer_tables(self):

        # TABLE ETUDIANTS

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS etudiants(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                matricule TEXT UNIQUE NOT NULL,
                nom TEXT NOT NULL,
                prenom TEXT NOT NULL,
                filiere TEXT,
                niveau TEXT,
                moyenne REAL NOT NULL CHECK(moyenne BETWEEN 0 AND 20),
                mention TEXT,
                telephone TEXT,
                email TEXT
            )
        """)

        self.verifier_colonne("etudiants", "filiere", "TEXT")

        # TABLE ORGANISMES

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS organismes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT UNIQUE NOT NULL,
                adresse TEXT,
                telephone TEXT,
                email TEXT,
                seuil_moyenne REAL NOT NULL
                    CHECK(seuil_moyenne BETWEEN 0 AND 20)
            )
        """)

        # TABLE BAREMES

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bareme_mentions(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mention TEXT UNIQUE NOT NULL,
                moyenne_min REAL NOT NULL,
                moyenne_max REAL NOT NULL,
                montant_mensuel REAL NOT NULL,
                CHECK(moyenne_min <= moyenne_max),
                CHECK(montant_mensuel >= 0)
            )
        """)

        # TABLE BOURSES

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bourses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                etudiant_id INTEGER NOT NULL,
                organisme_id INTEGER NOT NULL,
                mention_attribution TEXT NOT NULL,
                montant_mensuel REAL NOT NULL,
                date_debut TEXT NOT NULL,
                date_fin TEXT NOT NULL,
                statut TEXT DEFAULT 'Active',

                FOREIGN KEY (etudiant_id)
                    REFERENCES etudiants(id),

                FOREIGN KEY (organisme_id)
                    REFERENCES organismes(id),

                CHECK(date_debut <= date_fin),
                CHECK(montant_mensuel > 0),
                CHECK(statut IN (
                    'Active',
                    'Suspendue',
                    'Terminée'
                ))
            )
        """)

        # TABLE DOSSIERS

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS dossiers(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                etudiant_id INTEGER NOT NULL,
                organisme_id INTEGER NOT NULL,
                date_depot TEXT NOT NULL,
                statut TEXT DEFAULT 'En attente',
                observation TEXT,

                FOREIGN KEY (etudiant_id)
                    REFERENCES etudiants(id),

                FOREIGN KEY (organisme_id)
                    REFERENCES organismes(id),

                CHECK(statut IN (
                    'En attente',
                    'Validé',
                    'Rejeté'
                ))
            )
        """)

        # TABLE PAIEMENTS

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS paiements(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bourse_id INTEGER NOT NULL,
                mois TEXT NOT NULL,
                montant_paye REAL NOT NULL,
                date_paiement TEXT NOT NULL,
                observation TEXT,

                FOREIGN KEY (bourse_id)
                    REFERENCES bourses(id),

                UNIQUE(bourse_id, mois),
                CHECK(montant_paye > 0)
            )
        """)

        # TABLE UTILISATEURS

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom_utilisateur TEXT UNIQUE NOT NULL,
                role TEXT DEFAULT 'Agent'
                    CHECK(role IN ('Administrateur', 'Agent')),
                mot_de_passe TEXT
            )
        """)

        # MIGRATION DES ANCIENNES BASES

        self.verifier_colonne(
            "utilisateurs",
            "mot_de_passe",
            "TEXT"
        )

        self.verifier_colonne(
            "utilisateurs",
            "role",
            "TEXT DEFAULT 'Agent'"
        )

        # TABLE HISTORIQUE

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS historique(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type_action TEXT NOT NULL,
                description TEXT NOT NULL,
                date_action TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # BAREMES PAR DEFAUT

        baremes = [
            ("Passable", 10, 11.99, 30000),
            ("Assez bien", 12, 13.99, 50000),
            ("Bien", 14, 15.99, 75000),
            ("Très bien", 16, 17.99, 100000),
            ("Excellent", 18, 20, 150000)
        ]

        self.cursor.executemany("""
            INSERT OR IGNORE INTO bareme_mentions
            (mention, moyenne_min, moyenne_max, montant_mensuel)
            VALUES (?, ?, ?, ?)
        """, baremes)

        self.conn.commit()

    # VERIFICATION ET AJOUT AUTOMATIQUE DES COLONNES

    def verifier_colonne(self, table, colonne, definition):

        self.cursor.execute(f"PRAGMA table_info({table})")

        colonnes = [
            element[1]
            for element in self.cursor.fetchall()
        ]

        if colonne not in colonnes:

            self.cursor.execute(
                f"ALTER TABLE {table} ADD COLUMN {colonne} {definition}"
            )

    # FERMETURE

    def fermer(self):
        self.conn.close()
