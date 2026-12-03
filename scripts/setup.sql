-- ============================================================
-- data-science-project-2 · Veritabanı kurulumu
--
-- pgAdmin: bu dosyayı Query Tool'da aç ve TAMAMINI tek seferde
-- çalıştır (F5). Komutları tek tek seçip çalıştırma.
-- Terminal: python scripts/init_db.py
--
-- Tekrar çalıştırmak güvenlidir: tablolar her seferinde silinip
-- baştan kurulur, veriler çoğalmaz.
-- ============================================================

-- Önceki çalıştırmalardan ya da diğer projelerden kalan tabloları sil
DROP TABLE IF EXISTS students, courses, instructors, enrollments, course_instructors CASCADE;

CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    age INT
);

CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100),
    category VARCHAR(50)
);

CREATE TABLE instructors (
    instructor_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    expertise VARCHAR(100)
);

CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(student_id),
    course_id INT REFERENCES courses(course_id),
    enrollment_date DATE
);

CREATE TABLE course_instructors (
    id SERIAL PRIMARY KEY,
    course_id INT REFERENCES courses(course_id),
    instructor_id INT REFERENCES instructors(instructor_id)
);

INSERT INTO students (first_name, last_name, email, age) VALUES
('Ahmet', 'Yılmaz', 'ahmet@example.com', 21),
('Ayşe', 'Demir', 'ayse@example.com', 23),
('Mehmet', 'Kaya', 'mehmet@example.com', 22),
('Zeynep', 'Aydın', 'zeynep@example.com', 24),
('Can', 'Öztürk', 'can@example.com', 20),
('Selin Ada', 'Koç', 'selin@example.com', 27);

-- Kurs ve kayıt satırları bilerek id sırasında eklenmedi: tablonun "doğal" sırası garanti değildir,
-- sıralı sonuç istiyorsan ORDER BY yazmalısın.
INSERT INTO courses (course_id, course_name, category) VALUES
(2, 'İleri SQL', 'Veritabanı'),
(5, 'Python ile SQL', 'Programlama'),
(1, 'SQL Temelleri', 'Veritabanı'),
(4, 'Python Giriş', 'Programlama'),
(3, 'JavaScript 101', 'Programlama');

INSERT INTO instructors (name, expertise) VALUES
('Ali Hoca', 'Veritabanı'),
('Elif Hoca', 'Frontend'),
('Murat Hoca', 'Backend');

INSERT INTO enrollments (enrollment_id, student_id, course_id, enrollment_date) VALUES
(3, 2, 1, '2023-10-01'),
(7, 2, 5, '2023-12-01'),
(1, 1, 1, '2023-10-01'),
(9, 3, 1, '2024-01-15'),
(4, 3, 3, '2023-09-20'),
(2, 1, 2, '2023-11-15'),
(8, 4, 2, '2023-12-05'),
(5, 4, 4, '2023-08-15'),
(6, 3, 3, '2024-02-10');

INSERT INTO course_instructors (course_id, instructor_id) VALUES
(5, 3),
(3, 2),
(1, 1),
(4, 3),
(2, 1);

-- course_id ve enrollment_id'leri elle verdiğimiz için SERIAL sayaçlarını en büyük id'ye çek
SELECT setval('courses_course_id_seq', (SELECT MAX(course_id) FROM courses));
SELECT setval('enrollments_enrollment_id_seq', (SELECT MAX(enrollment_id) FROM enrollments));
