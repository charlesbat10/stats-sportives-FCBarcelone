<?php

function listerMatchs(PDO $pdo): array
{
    $requete = $pdo->query(
        'SELECT m.id_match, m.date_heure, m.statut, m.score_domicile, m.score_exterieur, m.stade,
                domicile.nom AS equipe_domicile,
                exterieur.nom AS equipe_exterieur,
                competition.nom AS competition
         FROM matchs m
         INNER JOIN equipe domicile ON domicile.id_equipe = m.id_equipe_domicile
         INNER JOIN equipe exterieur ON exterieur.id_equipe = m.id_equipe_exterieur
         INNER JOIN competition ON competition.id_competition = m.id_competition
         ORDER BY m.date_heure'
    );

    return $requete->fetchAll();
}