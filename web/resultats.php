<?php

require __DIR__ . '/../src/Database.php';
require __DIR__ . '/../src/MatchRepository.php';
require __DIR__ . '/../src/Dates.php';

$matchs = listerMatchs(connecterBase());

require __DIR__ . '/../templates/resultats.php';