-- ============================================
--     BASE DE DONNÉES : MEDISCHOOL
-- ============================================

DROP DATABASE IF EXISTS MEDISCHOOL;
CREATE DATABASE MEDISCHOOL;
USE MEDISCHOOL;

-- ============================================
--  TABLE : ELEVE
-- ============================================
CREATE TABLE ELEVE (
    id_eleve INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    classe VARCHAR(20),
    sexe ENUM('M','F') NOT NULL,
    grp_sanguin ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-'),
    telephone_parent VARCHAR(20)
);

-- ============================================
--  TABLE : PERSONNEL_MEDICAL
-- ============================================
CREATE TABLE PERSONNEL_MEDICAL (
    id_personnel INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    grade VARCHAR(50) NOT NULL,   -- médecin, infirmier, admin...
    telephone VARCHAR(20),
    email VARCHAR(100)
);

-- ============================================
--  TABLE : DOSSIER_MEDICAL
-- ============================================
CREATE TABLE DOSSIER_MEDICAL (
    id_dossier INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT UNIQUE,
    antecedents TEXT,
    allergies TEXT,
    note_medicale INT CHECK (note_medicale BETWEEN 1 AND 10),
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve)
);

-- ============================================
--  TABLE : CONSULTATION
-- ============================================
CREATE TABLE CONSULTATION (
    id_consultation INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT,
    id_personnel INT,
    date_consultation DATE NOT NULL,
    motif TEXT,
    diagnostic TEXT,
    tension VARCHAR(10),
    temperature DECIMAL(4,1),
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);

-- ============================================
--  TABLE : VACCINATION
-- ============================================
CREATE TABLE VACCINATION (
    id_vaccination INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT,
    id_personnel INT,
    nom_vaccin VARCHAR(100) NOT NULL,
    date_vaccin DATE NOT NULL,
    rappel_necessaire BOOLEAN,
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);

-- ============================================
--  TABLE : PRESCRIPTION
-- ============================================
CREATE TABLE PRESCRIPTION (
    id_prescription INT AUTO_INCREMENT PRIMARY KEY,
    id_consultation INT,
    instructions TEXT NOT NULL,
    FOREIGN KEY (id_consultation) REFERENCES CONSULTATION(id_consultation)
);

-- ============================================
--  TABLE : ORDONNANCE (optionnel mais très utile)
-- ============================================
CREATE TABLE ORDONNANCE (
    id_ordonnance INT AUTO_INCREMENT PRIMARY KEY,
    id_prescription INT,
    medicament VARCHAR(100),
    dose VARCHAR(100),
    duree VARCHAR(100),
    FOREIGN KEY (id_prescription) REFERENCES PRESCRIPTION(id_prescription)
);

-- ============================================
--  TABLE : STATISTIQUES (ex: logs)
-- ============================================
CREATE TABLE LOG_ACTIONS (
    id_action INT AUTO_INCREMENT PRIMARY KEY,
    action VARCHAR(200),
    date_action DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO PERSONNEL_MEDICAL (nom, prenom, grade, telephone, email) VALUES
('El Hadfi', 'Youssef', 'Médecin Chef', '0612345678', 'y.elhadfi@medischool.ma'),
('Benali', 'Samira', 'Infirmière', '0623456789', 's.benali@medischool.ma'),
('Karim', 'Hicham', 'Assistant médical', '0634567890', 'h.karim@medischool.ma');


INSERT INTO ELEVE (nom, prenom, date_naissance, classe, sexe, grp_sanguin, telephone_parent) VALUES
('Ait Ali', 'Yassine', '2010-04-15', '6A', 'M', 'O+', '0654321789'),
('Bennani', 'Sofia', '2009-09-21', '5B', 'F', 'A+', '0678123456'),
('Rahimi', 'Omar', '2011-02-10', '4C', 'M', 'B-', '0645789123');


INSERT INTO DOSSIER_MEDICAL (id_eleve, antecedents, allergies, note_medicale) VALUES
(1, 'Asthme léger', 'Pollen', 8),
(2, 'Aucun antécédent', 'Aucune', 9),
(3, 'Fracture bras droit en 2019', 'Pénicilline', 7);



INSERT INTO CONSULTATION (id_eleve, id_personnel, date_consultation, motif, diagnostic, tension, temperature) VALUES
(1, 1, '2025-01-12', 'Difficulté respiratoire', 'Crise d’asthme légère', '12/8', 37.2),
(2, 2, '2025-02-05', 'Maux de tête', 'Fatigue + déshydratation', '11/7', 36.9),
(3, 1, '2025-01-28', 'Douleur au bras', 'Inflammation musculaire', '13/8', 37.1);



INSERT INTO VACCINATION (id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel_necessaire) VALUES
(1, 2, 'BCG', '2025-01-10', FALSE),
(2, 1, 'Hépatite B', '2025-02-01', TRUE),
(3, 2, 'Tétanos', '2025-01-15', FALSE);


INSERT INTO PRESCRIPTION (id_consultation, instructions) VALUES
(1, 'Ventoline 2 fois par jour pendant 1 semaine'),
(2, 'Repos + hydratation'),
(3, 'Anti-inflammatoires pendant 3 jours');

INSERT INTO ORDONNANCE (id_prescription, medicament, dose, duree) VALUES
(1, 'Ventoline', '2 inhalations', '7 jours'),
(2, 'Doliprane 500mg', '1 comprimé', '2 jours'),
(3, 'Ibuprofène', '400mg', '3 jours');


ALTER TABLE VACCINATION 
MODIFY COLUMN rappel_necessaire VARCHAR(5);


DROP TABLE IF EXISTS VACCINATION;
CREATE TABLE VACCINATION (
    id_vaccination INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT,
    id_personnel INT,
    nom_vaccin VARCHAR(100) NOT NULL,
    date_vaccin DATE NOT NULL,
    rappel_necessaire VARCHAR(5) NOT NULL,
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);
INSERT INTO VACCINATION (id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel_necessaire) VALUES
(1, 2, 'BCG', '2025-01-10', 'non'),
(2, 1, 'Hépatite B', '2025-02-01', 'oui'),
(3, 2, 'Tétanos', '2025-01-15', 'non');

