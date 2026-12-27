<?php

function formaterDateHeureParis(string $dateHeureUtc): string
{
    $date = new DateTimeImmutable($dateHeureUtc, new DateTimeZone('UTC'));

    return $date->setTimezone(new DateTimeZone('Europe/Paris'))->format('d/m/Y H:i');
}