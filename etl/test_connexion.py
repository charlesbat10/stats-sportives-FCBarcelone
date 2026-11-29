import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

connexion = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
)
print("Connexion à MySQL réussie")

curseur = connexion.cursor()
curseur.execute("SELECT COUNT(*) FROM joueur")
nombre_joueurs = curseur.fetchone()[0]
print(f"Nombre de joueurs dans la table : {nombre_joueurs}")

curseur.close()
connexion.close()