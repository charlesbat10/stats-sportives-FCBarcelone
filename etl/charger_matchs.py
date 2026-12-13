from datetime import datetime

import mysql.connector

from charger_joueurs import lire_json, ouvrir_connexion, DOSSIER_BRUT

FICHIER_MATCHS = DOSSIER_BRUT / "fixtures_2024-2025_2026-11-12.json"

REQUETE_INSERTION_SAISON = """
    INSERT INTO saison (id_saison, annee)
    VALUES (%(id_saison)s, %(annee)s)
    ON DUPLICATE KEY UPDATE annee = VALUES(annee)
"""

REQUETE_INSERTION_COMPETITION = """
    INSERT INTO competition (id_competition, nom, pays)
    VALUES (%(id_competition)s, %(nom)s, %(pays)s)
    ON DUPLICATE KEY UPDATE nom = VALUES(nom), pays = VALUES(pays)
"""

REQUETE_INSERTION_EQUIPE = """
    INSERT INTO equipe (id_equipe, nom, logo)
    VALUES (%(id_equipe)s, %(nom)s, %(logo)s)
    ON DUPLICATE KEY UPDATE nom = VALUES(nom), logo = VALUES(logo)
"""

REQUETE_INSERTION_MATCH = """
    INSERT INTO matchs
        (id_match, date_heure, statut, score_domicile, score_exterieur, stade,
         id_equipe_domicile, id_equipe_exterieur, id_competition, id_saison)
    VALUES
        (%(id_match)s, %(date_heure)s, %(statut)s, %(score_domicile)s,
         %(score_exterieur)s, %(stade)s, %(id_equipe_domicile)s,
         %(id_equipe_exterieur)s, %(id_competition)s, %(id_saison)s)
    ON DUPLICATE KEY UPDATE
        date_heure = VALUES(date_heure),
        statut = VALUES(statut),
        score_domicile = VALUES(score_domicile),
        score_exterieur = VALUES(score_exterieur),
        stade = VALUES(stade)
"""


def convertir_date(texte_iso):
    return datetime.fromisoformat(texte_iso).replace(tzinfo=None)


def transformer_match(entree):
    return {
        "id_match": entree["fixture"]["id"],
        "date_heure": convertir_date(entree["fixture"]["date"]),
        "statut": entree["fixture"]["status"]["short"],
        "score_domicile": entree["goals"]["home"],
        "score_exterieur": entree["goals"]["away"],
        "stade": entree["fixture"]["venue"]["name"],
        "id_equipe_domicile": entree["teams"]["home"]["id"],
        "id_equipe_exterieur": entree["teams"]["away"]["id"],
        "id_competition": entree["league"]["id"],
        "id_saison": entree["league"]["season"],
    }


def transformer_equipe(equipe):
    return {
        "id_equipe": equipe["id"],
        "nom": equipe["name"],
        "logo": equipe["logo"],
    }


def transformer_competition(ligue):
    return {
        "id_competition": ligue["id"],
        "nom": ligue["name"],
        "pays": ligue["country"],
    }


def transformer_saison(ligue):
    return {
        "id_saison": ligue["season"],
        "annee": ligue["season"],
    }


def extraire_donnees():
    entrees = lire_json(FICHIER_MATCHS)["response"]
    equipes = {}
    competitions = {}
    saisons = {}
    for entree in entrees:
        for cote in ("home", "away"):
            equipe = transformer_equipe(entree["teams"][cote])
            equipes[equipe["id_equipe"]] = equipe
        competition = transformer_competition(entree["league"])
        competitions[competition["id_competition"]] = competition
        saison = transformer_saison(entree["league"])
        saisons[saison["id_saison"]] = saison
    matchs = [transformer_match(entree) for entree in entrees]
    return {
        "saisons": list(saisons.values()),
        "competitions": list(competitions.values()),
        "equipes": list(equipes.values()),
        "matchs": matchs,
    }


def inserer_donnees(connexion, donnees):
    curseur = connexion.cursor()
    try:
        curseur.executemany(REQUETE_INSERTION_SAISON, donnees["saisons"])
        curseur.executemany(REQUETE_INSERTION_COMPETITION, donnees["competitions"])
        curseur.executemany(REQUETE_INSERTION_EQUIPE, donnees["equipes"])
        curseur.executemany(REQUETE_INSERTION_MATCH, donnees["matchs"])
        connexion.commit()
    except mysql.connector.Error:
        connexion.rollback()
        raise
    finally:
        curseur.close()


if __name__ == "__main__":
    donnees = extraire_donnees()
    connexion = ouvrir_connexion()
    try:
        inserer_donnees(connexion, donnees)
        print(f"{len(donnees['saisons'])} saisons")
        print(f"{len(donnees['competitions'])} compétitions")
        print(f"{len(donnees['equipes'])} équipes")
        print(f"{len(donnees['matchs'])} matchs insérés ou mis à jour")
    finally:
        connexion.close()