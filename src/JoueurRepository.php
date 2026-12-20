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

function trouverJoueurParId(PDO $pdo, int $idJoueur): array|false
{
    $requete = $pdo->prepare(
        'SELECT id_joueur, prenom, nom, date_naissance, nationalite, poste, photo, est_effectif_actuel
         FROM joueur
         WHERE id_joueur = :id_joueur'
    );
    $requete->execute(['id_joueur' => $idJoueur]);

    return $requete->fetch();
}