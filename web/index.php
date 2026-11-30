<?php

require __DIR__ . '/../src/Database.php';
require __DIR__ . '/../src/JoueurRepository.php';

$joueurs = listerJoueurs(connecterBase());

require __DIR__ . '/../templates/joueurs.php';