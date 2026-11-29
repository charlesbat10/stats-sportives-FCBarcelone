import mysql.connector

from charger_joueurs import ouvrir_connexion, REQUETE_INSERTION_JOUEUR

JOUEUR_VALIDE = {
    "id_joueur": 999001,
    "nom": "Test",
    "prenom": "Valide",
    "date_naissance": "2000-01-01",
    "nationalite": "Spain",
    "poste": "Midfielder",
    "photo": None,
    "est_effectif_actuel": False,
}
JOUEUR_INVALIDE = {**JOUEUR_VALIDE, "id_joueur": 999002, "nom": None}


def compter_joueurs_test(connexion):
    curseur = connexion.cursor()
    curseur.execute("SELECT COUNT(*) FROM joueur WHERE id_joueur >= 999000")
    nombre = curseur.fetchone()[0]
    curseur.close()
    return nombre


connexion = ouvrir_connexion()
curseur = connexion.cursor()
try:
    curseur.execute(REQUETE_INSERTION_JOUEUR, JOUEUR_VALIDE)
    print(f"Après le joueur valide : {compter_joueurs_test(connexion)} joueur de test")
    curseur.execute(REQUETE_INSERTION_JOUEUR, JOUEUR_INVALIDE)
    connexion.commit()
except mysql.connector.Error as erreur:
    print(f"Erreur : {erreur}")
    connexion.rollback()
    print("Rollback effectué")
finally:
    curseur.close()

print(f"Après l'opération : {compter_joueurs_test(connexion)} joueur de test")
connexion.close()