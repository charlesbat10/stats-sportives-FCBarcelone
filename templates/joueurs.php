<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="utf-8">
    <title>Effectif du FC Barcelone</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <?php require __DIR__ . '/navigation.php'; ?>
    <main>
        <h1>Joueurs (<?= count($joueurs) ?>)</h1>
        <table>
            <thead>
                <tr><th>Nom</th><th>Prénom</th><th>Nationalité</th><th>Poste</th><th>Effectif actuel</th></tr>
            </thead>
            <tbody>
                <?php foreach ($joueurs as $joueur): ?>
                    <tr>
                        <td><a href="joueur.php?id=<?= $joueur['id_joueur'] ?>"><?= htmlspecialchars($joueur['nom']) ?></a></td>
                        <td><?= htmlspecialchars($joueur['prenom']) ?></td>
                        <td><?= htmlspecialchars($joueur['nationalite']) ?></td>
                        <td><?= htmlspecialchars($joueur['poste']) ?></td>
                        <td><?= $joueur['est_effectif_actuel'] ? 'Oui' : 'Non' ?></td>
                    </tr>
                <?php endforeach; ?>
            </tbody>
        </table>
    </main>
</body>
</html>