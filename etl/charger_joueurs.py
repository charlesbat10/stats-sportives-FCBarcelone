import json
import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

DOSSIER_BRUT = Path("data/raw")
FICHIER_EFFECTIF = DOSSIER_BRUT / "squad_2026-11-05.json"
PAGES_JOUEURS = sorted(DOSSIER_BRUT.glob("players_2024-2025_page*.json"))
REQUETE_INSERTION_JOUEUR = """
    INSERT INTO joueur
        (id_joueur, nom, prenom, date_naissance, nationalite, poste, photo, est_effectif_actuel)
    VALUES
        (%(id_joueur)s, %(nom)s, %(prenom)s, %(date_naissance)s,
         %(nationalite)s, %(poste)s, %(photo)s, %(est_effectif_actuel)s)
    ON DUPLICATE KEY UPDATE
        nom = VALUES(nom),
        prenom = VALUES(prenom),
        date_naissance = VALUES(date_naissance),
        nationalite = VALUES(nationalite),
        poste = VALUES(poste),
        photo = VALUES(photo),
        est_effectif_actuel = VALUES(est_effectif_actuel)
"""


def lire_json(chemin):
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)


def minutes_totales(statistiques):
    return sum(ligne["games"]["minutes"] or 0 for ligne in statistiques)


def charger_ids_effectif_actuel():
    donnees = lire_json(FICHIER_EFFECTIF)
    return {joueur["id"] for joueur in donnees["response"][0]["players"]}


def transformer_joueur(entree, ids_effectif_actuel):
    joueur = entree["player"]
    return {
        "id_joueur": joueur["id"],
        "nom": joueur["lastname"] or joueur["name"],
        "prenom": joueur["firstname"],
        "date_naissance": joueur["birth"]["date"],
        "nationalite": joueur["nationality"],
        "poste": entree["statistics"][0]["games"]["position"],
        "photo": joueur["photo"],
        "est_effectif_actuel": joueur["id"] in ids_effectif_actuel,
    }


def extraire_joueurs():
    ids_effectif_actuel = charger_ids_effectif_actuel()
    joueurs = []
    for page in PAGES_JOUEURS:
        for entree in lire_json(page)["response"]:
            if minutes_totales(entree["statistics"]) > 0:
                joueurs.append(transformer_joueur(entree, ids_effectif_actuel))
    return joueurs


def ouvrir_connexion():
    load_dotenv()
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def inserer_joueurs(connexion, joueurs):
    curseur = connexion.cursor()
    try:
        curseur.executemany(REQUETE_INSERTION_JOUEUR, joueurs)
        connexion.commit()
    except mysql.connector.Error:
        connexion.rollback()
        raise
    finally:
        curseur.close()


if __name__ == "__main__":
    joueurs = extraire_joueurs()
    connexion = ouvrir_connexion()
    try:
        inserer_joueurs(connexion, joueurs)
        print(f"{len(joueurs)} joueurs insérés ou mis à jour")
    finally:
        connexion.close()