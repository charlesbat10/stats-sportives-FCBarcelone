<?php

require __DIR__ . '/../src/Database.php';
require __DIR__ . '/../src/JoueurRepository.php';

$idJoueur = filter_input(INPUT_GET, 'id', FILTER_VALIDATE_INT);
$joueur = $idJoueur ? trouverJoueurParId(connecterBase(), $idJoueur) : false;

if ($joueur === false) {
    http_response_code(404);
    require __DIR__ . '/../templates/joueur_introuvable.php';
    exit;
}

require __DIR__ . '/../templates/joueur.php';