DROP DATABASE IF EXISTS fcb_stats;
CREATE DATABASE IF NOT EXISTS fcb_stats
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE fcb_stats;

CREATE TABLE competition (
  id_competition INT PRIMARY KEY,
  nom VARCHAR(100) NOT NULL,
  pays VARCHAR(60)
);

CREATE TABLE saison (
  id_saison INT PRIMARY KEY,
  annee INT NOT NULL
);

CREATE TABLE equipe (
  id_equipe INT PRIMARY KEY,
  nom VARCHAR(100) NOT NULL,
  pays VARCHAR(60),
  logo VARCHAR(255)
);

CREATE TABLE joueur (
  id_joueur INT PRIMARY KEY,
  nom VARCHAR(100) NOT NULL,
  prenom VARCHAR(100),
  date_naissance DATE,
  nationalite VARCHAR(60),
  poste VARCHAR(30),
  photo VARCHAR(255),
  est_effectif_actuel BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE journee (
  id_journee INT AUTO_INCREMENT PRIMARY KEY,
  id_competition INT NOT NULL,
  id_saison INT NOT NULL,
  numero INT NOT NULL,
  date_journee DATE,
  UNIQUE (id_competition, id_saison, numero),
  FOREIGN KEY (id_competition) REFERENCES competition(id_competition),
  FOREIGN KEY (id_saison) REFERENCES saison(id_saison)
);

CREATE TABLE matchs (
  id_match INT PRIMARY KEY,
  date_heure DATETIME NOT NULL,
  statut VARCHAR(30),
  score_domicile INT,
  score_exterieur INT,
  stade VARCHAR(120),
  id_equipe_domicile INT NOT NULL,
  id_equipe_exterieur INT NOT NULL,
  id_competition INT NOT NULL,
  id_saison INT NOT NULL,
  id_journee INT NULL,
  FOREIGN KEY (id_equipe_domicile) REFERENCES equipe(id_equipe),
  FOREIGN KEY (id_equipe_exterieur) REFERENCES equipe(id_equipe),
  FOREIGN KEY (id_competition) REFERENCES competition(id_competition),
  FOREIGN KEY (id_saison) REFERENCES saison(id_saison),
  FOREIGN KEY (id_journee) REFERENCES journee(id_journee)
);

CREATE TABLE but (
  id_but INT AUTO_INCREMENT PRIMARY KEY,
  minute INT NOT NULL,
  type VARCHAR(30),
  id_match INT NOT NULL,
  id_joueur INT NOT NULL,
  FOREIGN KEY (id_match) REFERENCES matchs(id_match),
  FOREIGN KEY (id_joueur) REFERENCES joueur(id_joueur)
);

CREATE TABLE classement (
  id_equipe INT NOT NULL,
  id_competition INT NOT NULL,
  id_saison INT NOT NULL,
  id_journee INT NOT NULL,
  rang INT NOT NULL,
  points INT NOT NULL DEFAULT 0,
  victoires INT NOT NULL DEFAULT 0,
  nuls INT NOT NULL DEFAULT 0,
  defaites INT NOT NULL DEFAULT 0,
  buts_pour INT NOT NULL DEFAULT 0,
  buts_contre INT NOT NULL DEFAULT 0,
  PRIMARY KEY (id_equipe, id_competition, id_saison, id_journee),
  FOREIGN KEY (id_equipe) REFERENCES equipe(id_equipe),
  FOREIGN KEY (id_competition) REFERENCES competition(id_competition),
  FOREIGN KEY (id_saison) REFERENCES saison(id_saison),
  FOREIGN KEY (id_journee) REFERENCES journee(id_journee)
);

CREATE TABLE statistiques_joueur (
  id_joueur INT NOT NULL,
  id_equipe INT NOT NULL,
  id_competition INT NOT NULL,
  id_saison INT NOT NULL,
  matchs_joues INT NOT NULL DEFAULT 0,
  buts INT NOT NULL DEFAULT 0,
  passes_decisives INT NOT NULL DEFAULT 0,
  minutes INT NOT NULL DEFAULT 0,
  cartons_jaunes INT NOT NULL DEFAULT 0,
  cartons_rouges INT NOT NULL DEFAULT 0,
  PRIMARY KEY (id_joueur, id_equipe, id_competition, id_saison),
  FOREIGN KEY (id_joueur) REFERENCES joueur(id_joueur),
  FOREIGN KEY (id_equipe) REFERENCES equipe(id_equipe),
  FOREIGN KEY (id_competition) REFERENCES competition(id_competition),
  FOREIGN KEY (id_saison) REFERENCES saison(id_saison)
);

CREATE TABLE statistiques_equipe (
  id_match INT NOT NULL,
  id_equipe INT NOT NULL,
  possession DECIMAL(5,2),
  tirs INT NOT NULL DEFAULT 0,
  tirs_cadres INT NOT NULL DEFAULT 0,
  corners INT NOT NULL DEFAULT 0,
  fautes INT NOT NULL DEFAULT 0,
  cartons_jaunes INT NOT NULL DEFAULT 0,
  cartons_rouges INT NOT NULL DEFAULT 0,
  PRIMARY KEY (id_match, id_equipe),
  FOREIGN KEY (id_match) REFERENCES matchs(id_match),
  FOREIGN KEY (id_equipe) REFERENCES equipe(id_equipe)
);