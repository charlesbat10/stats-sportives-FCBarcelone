<?php

require __DIR__ . '/../src/Database.php';
require __DIR__ . '/../src/MatchRepository.php';

$matchs = listerMatchs(connecterBase());

require __DIR__ . '/../templates/resultats.php';