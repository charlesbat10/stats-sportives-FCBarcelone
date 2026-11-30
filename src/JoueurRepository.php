<?php

function listerJoueurs(PDO $pdo): array
{
    $requete = $pdo->query(
        'SELECT id_joueur, nom, prenom, nationalite, poste, est_effectif_actuel
         FROM joueur
         ORDER BY est_effectif_actuel DESC, nom'
    );

    return $requete->fetchAll();
}