-- TP7 - Requêtes SQL des exercices 4 à 10 (PostgreSQL)

-- Exercice 4 : création de la base de données
CREATE DATABASE db_persons;

-- Exercice 5 : liste des bases de données
SELECT datname FROM pg_database;

-- Exercice 6 : création de la table person (dans la base db_persons)
CREATE TABLE person (id INT PRIMARY KEY,
                     nom VARCHAR(20),
                     prenom VARCHAR(20),
                     points FLOAT);

-- Exercice 7 : liste des tables
SELECT table_name FROM information_schema.tables
WHERE table_schema = 'public';

-- Exercice 8 : lire le contenu d'une table
SELECT * FROM person;
SELECT * FROM person LIMIT 5;
SELECT nom FROM person LIMIT 5;

-- Exercice 9 : structure d'une table
SELECT column_name, data_type FROM information_schema.columns
WHERE table_name = 'person';

-- Exercice 10 : CRUD sur la table person
-- Insertion de 2 lignes
INSERT INTO person VALUES (1, 'JOHN', 'DOE', 15);
INSERT INTO person VALUES (2, 'BOB', 'CARLTON', 9);

-- Sélection de toutes les colonnes
SELECT * FROM person;

-- Sélection de 2 colonnes
SELECT nom, prenom FROM person;

-- Suppression de la ligne qui a id = 2
DELETE FROM person WHERE id = 2;

-- Modification des points de la ligne qui a id = 1
UPDATE person SET points = 18 WHERE id = 1;
