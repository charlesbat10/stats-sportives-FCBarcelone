<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="utf-8">
    <title><?= htmlspecialchars($joueur['prenom'] . ' ' . $joueur['nom']) ?></title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <?php require __DIR__ . '/navigation.php'; ?>
    <main>
    <a href="index.php">Retour à l'effectif</a>
    <h1><?= htmlspecialchars($joueur['prenom'] . ' ' . $joueur['nom']) ?></h1>
    <img class="photo-joueur" src="<?= htmlspecialchars($joueur['photo']) ?>" alt="Photo de <?= htmlspecialchars($joueur['prenom'] . ' ' . $joueur['nom']) ?>">
    <ul>
        <li>Poste : <?= htmlspecialchars($joueur['poste']) ?></li>
        <li>Nationalité : <?= htmlspecialchars($joueur['nationalite']) ?></li>
        <li>Date de naissance : <?= htmlspecialchars(date('d/m/Y', strtotime($joueur['date_naissance']))) ?></li>
        <li>Effectif actuel : <?= $joueur['est_effectif_actuel'] ? 'Oui' : 'Non' ?></li>
    </ul>
    </main>
</body>
</html>