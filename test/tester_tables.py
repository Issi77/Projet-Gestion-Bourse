from database.db_connection import Database

db = Database()
db.creer_tables()

db.cursor.execute("PRAGMA table_info(utilisateurs)")

for colonne in db.cursor.fetchall():
    print(colonne[1])

db.fermer()