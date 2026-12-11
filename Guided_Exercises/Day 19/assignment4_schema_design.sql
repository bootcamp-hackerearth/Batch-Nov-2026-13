

USE library_practice;


SELECT * FROM books;


ALTER TABLE books
ADD COLUMN publisher VARCHAR(100);

DESCRIBE books;

SELECT * FROM books;




ALTER TABLE books
MODIFY COLUMN title VARCHAR(250) NOT NULL;

DESCRIBE books;

SELECT * FROM books;



ALTER TABLE books
ADD COLUMN practice_note VARCHAR(100);

DESCRIBE books;




ALTER TABLE books
DROP COLUMN practice_note;

DESCRIBE books;

SELECT * FROM books;




CREATE INDEX idx_books_author_id
ON books(author_id);


CREATE INDEX idx_books_published_year
ON books(published_year);


SHOW INDEX FROM books;


SELECT * FROM books
WHERE author_id = 1;

SELECT * FROM books
WHERE published_year = 1999;


-- GYM MANAGEMENT SYSTEM



-- STEP 1: CREATE DATABASE

CREATE DATABASE IF NOT EXISTS gym_management;

USE gym_management;


DROP TABLE IF EXISTS class_bookings;
DROP TABLE IF EXISTS trainers;
DROP TABLE IF EXISTS members;



CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    phone VARCHAR(15) UNIQUE,
    join_date DATE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'active',

    CONSTRAINT chk_member_status
    CHECK (status IN ('active', 'inactive'))
);


CREATE TABLE trainers (
    trainer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    specialization VARCHAR(100) NOT NULL,
    experience_years INT NOT NULL,

    CONSTRAINT chk_experience
    CHECK (experience_years >= 0)
);


CREATE TABLE class_bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,

    member_id INT NOT NULL,
    trainer_id INT NOT NULL,

    class_datetime DATETIME NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'booked',

    CONSTRAINT fk_booking_member
    FOREIGN KEY (member_id)
    REFERENCES members(member_id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE,

    CONSTRAINT fk_booking_trainer
    FOREIGN KEY (trainer_id)
    REFERENCES trainers(trainer_id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE,

    CONSTRAINT chk_booking_status
    CHECK (status IN ('booked', 'completed', 'cancelled')),

    CONSTRAINT uq_member_trainer_datetime
    UNIQUE (member_id, trainer_id, class_datetime)
);


CREATE INDEX idx_booking_datetime
ON class_bookings(class_datetime);

CREATE INDEX idx_booking_trainer
ON class_bookings(trainer_id);



INSERT INTO members
(name, email, phone, join_date)
VALUES
('Arun Kumar', 'arun@gmail.com', '9876543210', '2026-01-10'),
('Priya Sharma', 'priya@gmail.com', '9876543211', '2026-02-15');


INSERT INTO trainers
(name, email, specialization, experience_years)
VALUES
('Rahul', 'rahul@gmail.com', 'Yoga', 5),
('Meena', 'meena@gmail.com', 'Fitness', 8);


INSERT INTO class_bookings
(member_id, trainer_id, class_datetime)
VALUES
(1, 1, '2026-12-15 09:00:00'),
(1, 2, '2026-12-15 09:00:00'),
(2, 1, '2026-12-15 09:00:00');


SELECT * FROM members;


SELECT * FROM trainers;


SELECT * FROM class_bookings;


SELECT
    cb.booking_id,
    m.name AS member_name,
    t.name AS trainer_name,
    t.specialization,
    cb.class_datetime,
    cb.status

FROM class_bookings cb

JOIN members m
ON cb.member_id = m.member_id

JOIN trainers t
ON cb.trainer_id = t.trainer_id;


SHOW INDEX FROM class_bookings;


