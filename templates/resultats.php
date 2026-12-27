<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="utf-8">
    <title>Résultats du FC Barcelone 24/25</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <?php require __DIR__ . '/navigation.php'; ?>
    <main>
    <h1>Matchs 24/25 (<?= count($matchs) ?>)</h1>
    <table>
        <thead>
            <tr><th>Date</th><th>Compétition</th><th>Domicile</th><th>Score</th><th>Extérieur</th><th>Stade</th></tr>
        </thead>
        <tbody>
            <?php foreach ($matchs as $match): ?>
                <tr>
                    <td><?= htmlspecialchars(date('d/m/Y H:i', strtotime($match['date_heure']))) ?></td>
                    <td><?= htmlspecialchars($match['competition']) ?></td>
                    <td><?= htmlspecialchars($match['equipe_domicile']) ?></td>
                    <td><?= $match['score_domicile'] ?> - <?= $match['score_exterieur'] ?></td>
                    <td><?= htmlspecialchars($match['equipe_exterieur']) ?></td>
                    <td><?= htmlspecialchars($match['stade']) ?></td>
                </tr>
            <?php endforeach; ?>
        </tbody>
    </table>
    </main>
</body>
</html>