USE library_practice;

DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(150) NOT NULL,
    published_year YEAR NOT NULL,
    isbn VARCHAR(20) NOT NULL UNIQUE,
    author_id INT,
    rating DECIMAL(4,2),
    status VARCHAR(20) DEFAULT 'unrated',
    CHECK (published_year BETWEEN 1450 AND 2100)
);
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Test Book', 2000, 'ISBN001', 1);
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Another Book', 2001, 'ISBN001', 1);
INSERT INTO books (published_year, isbn, author_id)
VALUES (2005, 'ISBN002', 1);

-- 0	24	17:17:00	INSERT INTO books (published_year, isbn, author_id)
--  VALUES (2005, 'ISBN002', 1)	Error Code: 1364. Field 'title' doesn't have a default value	0.016 sec
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Old Book', 1200, 'ISBN003', 1);
-- 0	25	17:30:08	INSERT INTO books (title, published_year, isbn, author_id)
--  VALUES ('Old Book', 1200, 'ISBN003', 1)	Error Code: 1264. Out of range value for column 'published_year' at row 1	0.016 sec

INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Old Book', 1200, 'ISBN003', 1);
-- 0	26	17:33:35	INSERT INTO books (title, published_year, isbn, author_id)
--  VALUES ('Old Book', 1200, 'ISBN003', 1)	Error Code: 1264. Out of range value for column 'published_year' at row 1	0.000 sec
INSERT INTO books (title, published_year, author_id)
VALUES ('No ISBN Book', 2010, 1);
-- 0	27	17:34:15	INSERT INTO books (title, published_year, author_id)
--  VALUES ('No ISBN Book', 2010, 1)	Error Code: 1364. Field 'isbn' doesn't have a default value	0.000 sec
INSERT INTO books (title, published_year, isbn, author_id, rating)
VALUES ('Python Basics', 2024, 'ISBN004', 1, 8.75);
SELECT * FROM books;