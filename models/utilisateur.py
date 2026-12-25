
import sqlite3
import hashlib
import secrets


class Utilisateur:

    def __init__(self, nom_utilisateur, mot_de_passe, role="Agent"):

        self.nom_utilisateur = nom_utilisateur
        self.mot_de_passe = mot_de_passe
        self.role = role

    # GENERATION DU HASH

    @staticmethod
    def hasher_mot_de_passe(mot_de_passe):

        sel = secrets.token_bytes(16)

        empreinte = hashlib.pbkdf2_hmac(
            "sha256",
            mot_de_passe.encode("utf-8"),
            sel,
            600000
        )

        return sel.hex() + ":" + empreinte.hex()

    # VERIFICATION DU MOT DE PASSE

    @staticmethod
    def verifier_mot_de_passe(mot_de_passe, hash_stocke):

        try:

            sel_hex, empreinte_hex = hash_stocke.split(":")

            sel = bytes.fromhex(sel_hex)

            empreinte = hashlib.pbkdf2_hmac(
                "sha256",
                mot_de_passe.encode("utf-8"),
                sel,
                600000
            )

            return secrets.compare_digest(
                empreinte.hex(),
                empreinte_hex
            )

        except (ValueError, TypeError):

            return False

    # AJOUT D'UN UTILISATEUR

    def ajouter(self):

        from database.db_connection import Database

        db = Database()

        try:

            hash_password = self.hasher_mot_de_passe(
                self.mot_de_passe
            )

            db.cursor.execute("""
                INSERT INTO utilisateurs
                (nom_utilisateur, mot_de_passe, role)
                VALUES (?, ?, ?)
            """, (
                self.nom_utilisateur,
                hash_password,
                self.role
            ))

            db.conn.commit()

            print("Utilisateur ajouté avec succès.")

            return True

        except sqlite3.IntegrityError as erreur:

            print("Erreur : cet utilisateur existe déjà ou les données sont invalides.")
            print(erreur)

            return False

        except Exception as erreur:

            print("Erreur lors de l'ajout :", erreur)

            return False

        finally:

            db.fermer()

    # RECHERCHE D'UN UTILISATEUR

    @staticmethod
    def rechercher(nom_utilisateur):

        from database.db_connection import Database

        db = Database()

        try:

            db.cursor.execute("""
                SELECT id, nom_utilisateur, mot_de_passe, role
                FROM utilisateurs
                WHERE nom_utilisateur = ?
            """, (nom_utilisateur,))

            return db.cursor.fetchone()

        finally:

            db.fermer()
