USE library_practice;
ALTER TABLE books
ADD COLUMN publisher VARCHAR(100);
DESCRIBE books;
ALTER TABLE books
MODIFY title VARCHAR(200) NOT NULL;
DESCRIBE books;
ALTER TABLE books
ADD COLUMN practice_note VARCHAR(100);
DESCRIBE books;
ALTER TABLE books
DROP COLUMN practice_note;
DESCRIBE books;
CREATE INDEX idx_books_author
ON books(author_id);

CREATE INDEX idx_books_title
ON books(title);
SHOW INDEX FROM books;

CREATE DATABASE gym_management;
USE gym_management;
SELECT DATABASE();
CREATE TABLE members (
    member_id INT PRIMARY KEY AUTO_INCREMENT,
    member_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(15) UNIQUE
);

CREATE TABLE trainers (
    trainer_id INT PRIMARY KEY AUTO_INCREMENT,
    trainer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    class_name VARCHAR(100) NOT NULL
);
SHOW TABLES;
CREATE TABLE bookings (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT NOT NULL,
    trainer_id INT NOT NULL,
    booking_date DATE NOT NULL,
    booking_time TIME NOT NULL,
    status VARCHAR(20) DEFAULT 'booked',
    CHECK (status IN ('booked', 'cancelled', 'completed')),
    UNIQUE (member_id, trainer_id, booking_date, booking_time),

    FOREIGN KEY (member_id)
    REFERENCES members(member_id)
    ON DELETE RESTRICT,

    FOREIGN KEY (trainer_id)
    REFERENCES trainers(trainer_id)
    ON DELETE RESTRICT
);
SHOW TABLES;
DESCRIBE bookings;
INSERT INTO members (member_name, email, phone)
VALUES
('Arun', 'arun@gmail.com', '9876543210'),
('Priya', 'priya@gmail.com', '9876543211');
INSERT INTO trainers (trainer_name, email, class_name)
VALUES
('Kumar', 'kumar@gmail.com', 'Yoga'),
('Divya', 'divya@gmail.com', 'Fitness');
SELECT * FROM members;
SELECT * FROM trainers;
INSERT INTO bookings
(member_id, trainer_id, booking_date, booking_time)
VALUES
(1, 1, '2026-12-15', '09:00:00'),
(2, 1, '2026-12-15', '10:00:00'),
(1, 2, '2026-12-16', '11:00:00');
SELECT * FROM bookings;
INSERT INTO bookings
(member_id, trainer_id, booking_date, booking_time)
VALUES
(1, 1, '2026-12-15', '09:00:00');
CREATE INDEX idx_bookings_date
ON bookings(booking_date);
SHOW INDEX FROM bookings;
SELECT * FROM bookings;