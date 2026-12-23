
USE library_practice;

START TRANSACTION;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('SQL Practice Book 1', 2022,
'9782222222201', 1, 300.00);

SAVEPOINT sp_after_book1;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('SQL Practice Book 2', 2023,
'9782222222202', 1, 350.00);

SAVEPOINT sp_after_book2;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('SQL Practice Book 3', 2024,
'9782222222202', 1, 400.00);

ROLLBACK TO SAVEPOINT sp_after_book2;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('SQL Practice Book 3', 2024,
'9782222222203', 1, 400.00);

SELECT * FROM books
WHERE isbn IN (
'9782222222201',
'9782222222202',
'9782222222203'
);

COMMIT;


START TRANSACTION;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Savepoint Stretch 1', 2024,
'9783333333301', 1, 100.00);

SAVEPOINT first_point;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Savepoint Stretch 2', 2024,
'9783333333302', 1, 150.00);

SAVEPOINT second_point;

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Savepoint Stretch 3', 2024,
'9783333333303', 1, 200.00);

ROLLBACK TO SAVEPOINT first_point;

SELECT * FROM books
WHERE isbn IN (
'9783333333301',
'9783333333302',
'9783333333303'
);

COMMIT;


