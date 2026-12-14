-- Assignment 4: Schema Design

USE library_practice;

-- Add a new publisher column
ALTER TABLE books
ADD COLUMN publisher VARCHAR(100);

-- Verify table structure
DESCRIBE books;

-- Modify title column size
ALTER TABLE books
MODIFY COLUMN title VARCHAR(200);

-- Verify changes
DESCRIBE books;

-- Gym Management System Schema Design

CREATE DATABASE IF NOT EXISTS gym_management;

USE gym_management;

-- Table 1: Members
CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    member_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    join_date DATE NOT NULL
);

-- Table 2: Trainers
CREATE TABLE trainers (
    trainer_id INT AUTO_INCREMENT PRIMARY KEY,
    trainer_name VARCHAR(100) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    experience_years INT CHECK (experience_years >= 0)
);

-- Table 3: Class Bookings
CREATE TABLE class_bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    member_id INT NOT NULL,
    trainer_id INT NOT NULL,
    class_name VARCHAR(100) NOT NULL,
    booking_date DATE NOT NULL,
    FOREIGN KEY (member_id)
        REFERENCES members(member_id)
        ON DELETE CASCADE,
    FOREIGN KEY (trainer_id)
        REFERENCES trainers(trainer_id)
        ON DELETE RESTRICT
);

-- Indexes for faster searching
CREATE INDEX idx_member_email ON members(email);
CREATE INDEX idx_booking_date ON class_bookings(booking_date);

-- Verify all tables
DESCRIBE members;
DESCRIBE trainers;
DESCRIBE class_bookings;

-- Design note:
-- Members stores gym member information.
-- Trainers stores trainer information and specialization.
-- Class bookings connects members and trainers.
-- Primary keys uniquely identify each record.
-- Foreign keys maintain relationships between tables.
-- CASCADE deletes related bookings when a member is deleted.
-- RESTRICT prevents deleting a trainer with existing bookings.

-- Reflection:
-- A relational database organizes data into related tables.
-- Primary keys provide unique identification.
-- Foreign keys maintain referential integrity.
-- Indexes improve search performance.