-- ============================================================
--   BLOOD BANK MANAGEMENT SYSTEM
--   Department: Computer Science & Engineering
--   Institution: National Institute of Textile Engineering & Research (NITER)
--   Batch: CSE-04 | Level-02 | Term-02
--   Total Students: 73
--   Developed by: Arnob Biswas Antu (CS-2304049)
--   Supervised by: Umme Sara, Assistant Professor, CSE, NITER
-- ============================================================

DROP DATABASE IF EXISTS blood_bank_db;
CREATE DATABASE blood_bank_db;
USE blood_bank_db;

-- ============================================================
-- TABLE 1: users
-- ============================================================
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin', 'donor', 'patient', 'both', 'student') NOT NULL DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- TABLE 2: students
-- ============================================================
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    name VARCHAR(100) NOT NULL,
    roll VARCHAR(20) NOT NULL UNIQUE,
    age INT NOT NULL,
    gender ENUM('Male', 'Female') NOT NULL,
    blood_group ENUM('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-') NOT NULL,
    phone VARCHAR(15) NOT NULL UNIQUE,
    address TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- ============================================================
-- TABLE 3: donors
-- ============================================================
CREATE TABLE donors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    last_donation_date DATE,
    total_donations INT DEFAULT 0,
    is_eligible BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- ============================================================
-- TABLE 4: patients
-- ============================================================
CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    hospital VARCHAR(150),
    reason TEXT,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- ============================================================
-- TABLE 5: blood_stock
-- ============================================================
CREATE TABLE blood_stock (
    id INT AUTO_INCREMENT PRIMARY KEY,
    blood_group ENUM('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-') NOT NULL UNIQUE,
    units_available INT DEFAULT 0,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ============================================================
-- TABLE 6: donations
-- ============================================================
CREATE TABLE donations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    donor_id INT NOT NULL,
    blood_group ENUM('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-') NOT NULL,
    units INT DEFAULT 1,
    donation_date DATE NOT NULL,
    notes TEXT,
    FOREIGN KEY (donor_id) REFERENCES donors(id) ON DELETE CASCADE
);

-- ============================================================
-- TABLE 7: blood_requests
-- ============================================================
CREATE TABLE blood_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    blood_group ENUM('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-') NOT NULL,
    units_needed INT NOT NULL,
    required_date DATE NOT NULL,
    status ENUM('Pending', 'Approved', 'Rejected', 'Fulfilled') DEFAULT 'Pending',
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- ============================================================
-- TABLE 8: notifications
-- ============================================================
CREATE TABLE notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    from_user_id INT NOT NULL,
    to_user_id INT NOT NULL,
    request_id INT NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (from_user_id) REFERENCES users(id),
    FOREIGN KEY (to_user_id) REFERENCES users(id),
    FOREIGN KEY (request_id) REFERENCES blood_requests(id)
);


-- ============================================================
-- DATA: users (admin + 73 real students)
-- ============================================================
INSERT INTO users (username, password, role) VALUES
('admin', 'admin123', 'admin'),
('cs2203023', 'pass023', 'student'),
('cs2203024', 'pass024', 'student'),
('cs2203034', 'pass034', 'student'),
('cs2304001', 'pass001', 'student'),
('cs2304003', 'pass003', 'student'),
('cs2304006', 'pass006', 'student'),
('cs2304007', 'pass007', 'student'),
('cs2304008', 'pass008', 'student'),
('cs2304013', 'pass013', 'student'),
('cs2304016', 'pass016', 'student'),
('cs2304017', 'pass017', 'student'),
('cs2304018', 'pass018', 'student'),
('cs2304021', 'pass021', 'student'),
('cs2304022', 'pass022', 'student'),
('cs2304023', 'pass023', 'student'),
('cs2304024', 'pass024', 'student'),
('cs2304025', 'pass025', 'student'),
('cs2304028', 'pass028', 'student'),
('cs2304029', 'pass029', 'student'),
('cs2304030', 'pass030', 'student'),
('cs2304031', 'pass031', 'student'),
('cs2304033', 'pass033', 'student'),
('cs2304034', 'pass034', 'student'),
('cs2304035', 'pass035', 'student'),
('cs2304037', 'pass037', 'student'),
('cs2304040', 'pass040', 'student'),
('cs2304041', 'pass041', 'student'),
('cs2304043', 'pass043', 'student'),
('cs2304046', 'pass046', 'student'),
('cs2304048', 'pass048', 'student'),
('cs2304049', 'pass049', 'student'),
('cs2304050', 'pass050', 'student'),
('cs2304053', 'pass053', 'student'),
('cs2304055', 'pass055', 'student'),
('cs2304057', 'pass057', 'student'),
('cs2304059', 'pass059', 'student'),
('cs2304061', 'pass061', 'student'),
('cs2304064', 'pass064', 'student'),
('cs2304065', 'pass065', 'student'),
('cs2304066', 'pass066', 'student'),
('cs2304068', 'pass068', 'student'),
('cs2304069', 'pass069', 'student'),
('cs2304070', 'pass070', 'student'),
('cs2304071', 'pass071', 'student'),
('cs2304073', 'pass073', 'student'),
('cs2304075', 'pass075', 'student'),
('cs2304077', 'pass077', 'student'),
('cs2304078', 'pass078', 'student'),
('cs2304081', 'pass081', 'student'),
('cs2304082', 'pass082', 'student'),
('cs2304083', 'pass083', 'student'),
('cs2304084', 'pass084', 'student'),
('cs2304085', 'pass085', 'student'),
('cs2304086', 'pass086', 'student'),
('cs2304087', 'pass087', 'student'),
('cs2304088', 'pass088', 'student'),
('cs2304089', 'pass089', 'student'),
('cs2304090', 'pass090', 'student'),
('cs2304091', 'pass091', 'student'),
('cs2304092', 'pass092', 'student'),
('cs2304094', 'pass094', 'student'),
('cs2304096', 'pass096', 'student'),
('cs2304100', 'pass100', 'student'),
('cs2304106', 'pass106', 'student'),
('cs2304108', 'pass108', 'student'),
('cs2304110', 'pass110', 'student'),
('cs2304112', 'pass112', 'student'),
('cs2304113', 'pass113', 'student'),
('cs2304114', 'pass114', 'student'),
('cs2304115', 'pass115', 'student'),
('cs2304116', 'pass116', 'student'),
('cs2304118', 'pass118', 'student'),
('cs2304120', 'pass120', 'student');


-- ============================================================
-- DATA: students (73 real students from CSE Batch 04)
-- ============================================================
INSERT INTO students (user_id, name, roll, age, gender, blood_group, phone, address) VALUES
(2,  'Rafi Khan',                    'CS 2203023', 21, 'Male',   'B+',  '01711000001', 'Gazipur Sadar, Gazipur'),
(3,  'Afrida Jahan Shuchinta',       'CS 2203024', 21, 'Female', 'O+',  '01711000002', 'Tongi, Gazipur'),
(4,  'Meherin Akther Shifa',         'CS 2203034', 21, 'Female', 'B+',  '01711000003', 'Joydebpur, Gazipur'),
(5,  'Fardin Haque Ashir',           'CS 2304001', 20, 'Male',   'O+',  '01711000004', 'Mirpur, Dhaka'),
(6,  'Eyasul Haque',                 'CS 2304003', 20, 'Male',   'O+',  '01711000005', 'Uttara, Dhaka'),
(7,  'Umma Hani Saima',              'CS 2304006', 20, 'Female', 'O+',  '01711000006', 'Narsingdi Sadar, Narsingdi'),
(8,  'Al Rayhan Foysal',             'CS 2304007', 20, 'Male',   'A+',  '01711000007', 'Pubail, Gazipur'),
(9,  'Sarder Shehab',                'CS 2304008', 20, 'Male',   'B+',  '01711000008', 'Kaliakoir, Gazipur'),
(10, 'Lamia Hossain Alve',           'CS 2304013', 20, 'Female', 'B-',  '01711000009', 'Kapasia, Gazipur'),
(11, 'Prokrity Sarwar',              'CS 2304016', 20, 'Female', 'B+',  '01711000010', 'Sreepur, Gazipur'),
(12, 'M.A Mowin',                    'CS 2304017', 20, 'Male',   'B+',  '01711000011', 'Demra, Dhaka'),
(13, 'K M Shariar Haque Fahad',      'CS 2304018', 20, 'Male',   'B+',  '01711000012', 'Rampura, Dhaka'),
(14, 'MD. Shamim Islam Shanto',      'CS 2304021', 20, 'Male',   'B+',  '01711000013', 'Mohammadpur, Dhaka'),
(15, 'Shrayas Sarker',               'CS 2304022', 20, 'Male',   'O+',  '01711000014', 'Jatrabari, Dhaka'),
(16, 'MD. Shahed Rayhan',            'CS 2304023', 20, 'Male',   'O+',  '01711000015', 'Bhulta, Narayanganj'),
(17, 'Mohammad Abdul Ahad',          'CS 2304024', 20, 'Male',   'O+',  '01711000016', 'Kaliganj, Gazipur'),
(18, 'Shakhawat Hossain',            'CS 2304025', 20, 'Male',   'O+',  '01711000017', 'Gazipur Sadar, Gazipur'),
(19, 'Anika Rahman Mithiya',         'CS 2304028', 20, 'Female', 'B+',  '01711000018', 'Tongi, Gazipur'),
(20, 'Jasim Uddin Santo',            'CS 2304029', 20, 'Male',   'AB+', '01711000019', 'Joydebpur, Gazipur'),
(21, 'MD. Kamrul Hasan Mahin',       'CS 2304030', 20, 'Male',   'B+',  '01711000020', 'Mirpur, Dhaka'),
(22, 'Moshud Hasnath',               'CS 2304031', 20, 'Male',   'O+',  '01711000021', 'Uttara, Dhaka'),
(23, 'MD Sadial Hossain',            'CS 2304033', 20, 'Male',   'O+',  '01711000022', 'Pubail, Gazipur'),
(24, 'Juhayer Ahmed',                'CS 2304034', 20, 'Male',   'B+',  '01711000023', 'Kaliakoir, Gazipur'),
(25, 'MD. Nahidul Islam',            'CS 2304035', 20, 'Male',   'O+',  '01711000024', 'Kapasia, Gazipur'),
(26, 'Maitri Deb',                   'CS 2304037', 20, 'Female', 'B+',  '01711000025', 'Sreepur, Gazipur'),
(27, 'MD. Tanvir Ahmed',             'CS 2304040', 20, 'Male',   'B+',  '01711000026', 'Gazipur Sadar, Gazipur'),
(28, 'MD. Asikur Rahman',            'CS 2304041', 20, 'Male',   'O+',  '01711000027', 'Tongi, Gazipur'),
(29, 'MD. Eahsanul Islam Rafy',      'CS 2304043', 20, 'Male',   'B+',  '01711000028', 'Joydebpur, Gazipur'),
(30, 'MD. Tosikul Islam',            'CS 2304046', 20, 'Male',   'A+',  '01711000029', 'Mirpur, Dhaka'),
(31, 'MD. Omor Ali',                 'CS 2304048', 20, 'Male',   'O+',  '01711000030', 'Narsingdi Sadar, Narsingdi'),
(32, 'Arnob Biswas Antu',            'CS 2304049', 20, 'Male',   'B+',  '01711000031', 'Pubail, Gazipur'),
(33, 'Anika Bintay Amin',            'CS 2304050', 20, 'Female', 'A+',  '01711000032', 'Kaliakoir, Gazipur'),
(34, 'Sayed Ishrak Hossain Ishrak',  'CS 2304053', 20, 'Male',   'B+',  '01711000033', 'Kapasia, Gazipur'),
(35, 'Tofiq Hassan Shadhin',         'CS 2304055', 20, 'Male',   'O+',  '01711000034', 'Sreepur, Gazipur'),
(36, 'MD. Ashikur Rahaman Bhyain',   'CS 2304057', 20, 'Male',   'O+',  '01711000035', 'Demra, Dhaka'),
(37, 'MD. Zobaer Ahmed',             'CS 2304059', 20, 'Male',   'AB+', '01711000036', 'Rampura, Dhaka'),
(38, 'Maisha Sohel Prova',           'CS 2304061', 20, 'Female', 'B+',  '01711000037', 'Gazipur Sadar, Gazipur'),
(39, 'MD. Rahidul Islam Hridoy',     'CS 2304064', 20, 'Male',   'A+',  '01711000038', 'Tongi, Gazipur'),
(40, 'MD. Shuayeb Hossain',          'CS 2304065', 20, 'Male',   'AB+', '01711000039', 'Joydebpur, Gazipur'),
(41, 'Tufayel Haque',                'CS 2304066', 20, 'Male',   'B+',  '01711000040', 'Mirpur, Dhaka'),
(42, 'Asif Salman',                  'CS 2304068', 20, 'Male',   'B+',  '01711000041', 'Uttara, Dhaka'),
(43, 'Sumaiya Binte Hanif Niha',     'CS 2304069', 20, 'Female', 'O+',  '01711000042', 'Pubail, Gazipur'),
(44, 'Sumaira Islam',                'CS 2304070', 20, 'Female', 'O+',  '01711000043', 'Kaliakoir, Gazipur'),
(45, 'MD. Siam Hossain',             'CS 2304071', 20, 'Male',   'B+',  '01711000044', 'Kapasia, Gazipur'),
(46, 'Sadik Ahmed Talukdar',         'CS 2304073', 20, 'Male',   'O+',  '01711000045', 'Sreepur, Gazipur'),
(47, 'Umme Aiman',                   'CS 2304075', 20, 'Female', 'B+',  '01711000046', 'Gazipur Sadar, Gazipur'),
(48, 'Abir Hossain',                 'CS 2304077', 20, 'Male',   'B+',  '01711000047', 'Tongi, Gazipur'),
(49, 'MD Ashrafuzzaman Abid',        'CS 2304078', 20, 'Male',   'B+',  '01711000048', 'Joydebpur, Gazipur'),
(50, 'MD. Tahanur Islam',            'CS 2304081', 20, 'Male',   'O+',  '01711000049', 'Mirpur, Dhaka'),
(51, 'Apul Biswas',                  'CS 2304082', 20, 'Male',   'B+',  '01711000050', 'Narsingdi Sadar, Narsingdi'),
(52, 'Abdur Latif Liton',            'CS 2304083', 20, 'Male',   'B+',  '01711000051', 'Pubail, Gazipur'),
(53, 'Sahida Akter Rupa',            'CS 2304084', 20, 'Female', 'O-',  '01711000052', 'Kaliakoir, Gazipur'),
(54, 'Nusrat Zaman Ahasana',         'CS 2304085', 20, 'Female', 'B+',  '01711000053', 'Kapasia, Gazipur'),
(55, 'MD. Mehedi Hasan',             'CS 2304086', 20, 'Male',   'A+',  '01711000054', 'Sreepur, Gazipur'),
(56, 'Imran Hasan Udoy',             'CS 2304087', 20, 'Male',   'B+',  '01711000055', 'Demra, Dhaka'),
(57, 'Mst. Sabrina Akter Samia',     'CS 2304088', 20, 'Female', 'B+',  '01711000056', 'Gazipur Sadar, Gazipur'),
(58, 'MD. Jehad',                    'CS 2304089', 20, 'Male',   'A+',  '01711000057', 'Tongi, Gazipur'),
(59, 'Tasnia Akter Shifa',           'CS 2304090', 20, 'Female', 'B+',  '01711000058', 'Joydebpur, Gazipur'),
(60, 'Syed Ifrat Hasan Mahin',       'CS 2304091', 20, 'Male',   'B+',  '01711000059', 'Mirpur, Dhaka'),
(61, 'MD Sakibul Hassan Hridoy',     'CS 2304092', 20, 'Male',   'B+',  '01711000060', 'Uttara, Dhaka'),
(62, 'Antu Kumar Kundu',             'CS 2304094', 20, 'Male',   'O-',  '01711000061', 'Pubail, Gazipur'),
(63, 'Afran Iqbal Chy',              'CS 2304096', 20, 'Male',   'A+',  '01711000062', 'Kaliakoir, Gazipur'),
(64, 'MD. Ariful Islam',             'CS 2304100', 20, 'Male',   'B+',  '01711000063', 'Kapasia, Gazipur'),
(65, 'Riadul Islam',                 'CS 2304106', 20, 'Male',   'A+',  '01711000064', 'Sreepur, Gazipur'),
(66, 'M.M Mohtasim Shahriar',        'CS 2304108', 20, 'Male',   'O+',  '01711000065', 'Gazipur Sadar, Gazipur'),
(67, 'Miraj Kishur',                 'CS 2304110', 20, 'Male',   'O+',  '01711000066', 'Tongi, Gazipur'),
(68, 'Ainun Abir Sarker Akhi',       'CS 2304112', 20, 'Female', 'O+',  '01711000067', 'Joydebpur, Gazipur'),
(69, 'Faria Tasmim Roza',            'CS 2304113', 20, 'Female', 'A+',  '01711000068', 'Mirpur, Dhaka'),
(70, 'Afroja Alam Tani',             'CS 2304114', 20, 'Female', 'B+',  '01711000069', 'Narsingdi Sadar, Narsingdi'),
(71, 'MD Ruhan Hasan',               'CS 2304115', 20, 'Male',   'B+',  '01711000070', 'Pubail, Gazipur'),
(72, 'Samiha Rashid',                'CS 2304116', 20, 'Female', 'B+',  '01711000071', 'Kaliakoir, Gazipur'),
(73, 'Sumaiya Sultana',              'CS 2304118', 20, 'Female', 'A-',  '01711000072', 'Kapasia, Gazipur'),
(74, 'Neghla Tasfia',                'CS 2304120', 20, 'Female', 'A+',  '01711000073', 'Sreepur, Gazipur');


-- ============================================================
-- DATA: blood_stock (initial)
-- ============================================================
INSERT INTO blood_stock (blood_group, units_available) VALUES
('A+', 0), ('A-', 0), ('B+', 0), ('B-', 0),
('AB+', 0), ('AB-', 0), ('O+', 0), ('O-', 0);


-- ============================================================
-- DATA: donors (sample - first 15 students)
-- ============================================================
INSERT INTO donors (student_id, last_donation_date, total_donations, is_eligible) VALUES
(1,  '2025-01-10', 2, TRUE),
(2,  '2025-02-05', 1, TRUE),
(3,  '2025-03-01', 1, TRUE),
(4,  NULL,         0, TRUE),
(5,  '2025-01-25', 1, TRUE),
(6,  NULL,         0, TRUE),
(7,  '2025-03-10', 2, TRUE),
(8,  '2025-02-14', 1, TRUE),
(9,  '2025-03-05', 1, TRUE),
(10, '2025-01-30', 1, TRUE),
(11, NULL,         0, TRUE),
(12, '2025-02-20', 1, TRUE),
(13, NULL,         0, TRUE),
(14, '2025-03-12', 1, TRUE),
(15, '2025-01-08', 2, TRUE),
(32, NULL,         0, TRUE);


-- ============================================================
-- DATA: patients (sample)
-- ============================================================
INSERT INTO patients (student_id, hospital, reason) VALUES
(16, 'Dhaka Medical College Hospital', 'Surgery'),
(17, 'Square Hospital, Dhaka',         'Accident'),
(18, 'BSMMU Hospital',                 'Thalassemia'),
(19, 'Gazipur Sadar Hospital',         'Operation'),
(20, 'National Heart Foundation',      'Cardiac surgery'),
(21, 'Popular Hospital, Dhaka',        'Dengue'),
(22, 'Ibn Sina Hospital, Dhaka',       'Anemia'),
(23, 'United Hospital, Dhaka',         'Road accident'),
(24, 'Holy Family Hospital',           'Emergency'),
(25, 'Tongi General Hospital',         'Surgery');


-- ============================================================
-- DATA: donations (sample)
-- ============================================================
INSERT INTO donations (donor_id, blood_group, units, donation_date, notes) VALUES
(1,  'B+',  1, '2025-01-10', 'Voluntary donation'),
(1,  'B+',  1, '2024-07-10', 'Regular donation'),
(2,  'O+',  1, '2025-02-05', 'Voluntary donation'),
(3,  'B+',  1, '2025-03-01', 'Voluntary donation'),
(5,  'O+',  1, '2025-01-25', 'Voluntary donation'),
(7,  'A+',  1, '2025-03-10', 'Voluntary donation'),
(7,  'A+',  1, '2024-09-10', 'Regular donation'),
(8,  'B+',  1, '2025-02-14', 'Emergency donation'),
(9,  'O+',  1, '2025-03-05', 'Voluntary donation'),
(10, 'B+',  1, '2025-01-30', 'Voluntary donation'),
(12, 'O+',  1, '2025-02-20', 'Regular donation'),
(14, 'A+',  1, '2025-03-12', 'Voluntary donation'),
(15, 'O+',  1, '2025-01-08', 'Regular donation'),
(15, 'O+',  1, '2024-07-08', 'Regular donation');


-- ============================================================
-- UPDATE blood_stock based on donations
-- ============================================================
UPDATE blood_stock SET units_available = 3  WHERE blood_group = 'A+';
UPDATE blood_stock SET units_available = 0  WHERE blood_group = 'A-';
UPDATE blood_stock SET units_available = 4  WHERE blood_group = 'B+';
UPDATE blood_stock SET units_available = 0  WHERE blood_group = 'B-';
UPDATE blood_stock SET units_available = 0  WHERE blood_group = 'AB+';
UPDATE blood_stock SET units_available = 0  WHERE blood_group = 'AB-';
UPDATE blood_stock SET units_available = 5  WHERE blood_group = 'O+';
UPDATE blood_stock SET units_available = 0  WHERE blood_group = 'O-';


-- ============================================================
-- DATA: blood_requests (sample)
-- ============================================================
INSERT INTO blood_requests (patient_id, blood_group, units_needed, required_date, status) VALUES
(1,  'O+',  1, '2026-04-05', 'Approved'),
(2,  'O+',  1, '2026-04-08', 'Pending'),
(3,  'B+',  1, '2026-04-03', 'Fulfilled'),
(4,  'B+',  1, '2026-04-10', 'Pending'),
(5,  'A+',  1, '2026-04-06', 'Pending'),
(6,  'B+',  1, '2026-04-07', 'Rejected'),
(7,  'O+',  1, '2026-04-09', 'Pending'),
(8,  'O-',  1, '2026-04-02', 'Fulfilled'),
(9,  'A+',  2, '2026-04-12', 'Pending'),
(10, 'O+',  1, '2026-04-11', 'Approved');


-- ============================================================
-- USEFUL QUERIES
-- ============================================================

-- 1. Blood group distribution
SELECT blood_group, COUNT(*) AS total_students
FROM students
GROUP BY blood_group
ORDER BY total_students DESC;

-- 2. Current blood stock
SELECT blood_group, units_available,
       CASE
           WHEN units_available = 0 THEN 'Empty'
           WHEN units_available <= 2 THEN 'Low'
           ELSE 'Good'
       END AS status
FROM blood_stock
ORDER BY blood_group;

-- 3. All eligible donors
SELECT s.name, s.roll, s.blood_group, s.phone,
       d.total_donations, d.last_donation_date
FROM donors d
JOIN students s ON d.student_id = s.id
WHERE d.is_eligible = TRUE
ORDER BY s.blood_group, d.total_donations DESC;

-- 4. Pending blood requests
SELECT s.name AS patient_name, s.roll, br.blood_group,
       br.units_needed, br.required_date, br.status
FROM blood_requests br
JOIN patients p ON br.patient_id = p.id
JOIN students s ON p.student_id = s.id
WHERE br.status = 'Pending'
ORDER BY br.required_date;

-- 5. Monthly donation summary
SELECT MONTHNAME(donation_date) AS month,
       blood_group, SUM(units) AS total_units
FROM donations
GROUP BY MONTH(donation_date), blood_group
ORDER BY MONTH(donation_date);

-- 6. Male vs Female student count
SELECT gender, COUNT(*) AS total
FROM students
GROUP BY gender;

-- 7. Top donors
SELECT s.name, s.roll, s.blood_group,
       d.total_donations, d.last_donation_date
FROM donors d
JOIN students s ON d.student_id = s.id
WHERE d.total_donations > 0
ORDER BY d.total_donations DESC;

-- 8. Blood request status summary
SELECT status, COUNT(*) AS total
FROM blood_requests
GROUP BY status;
