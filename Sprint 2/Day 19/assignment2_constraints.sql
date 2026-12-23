
CREATE DATABASE IF NOT EXISTS library_practice;
USE library_practice;

DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    published_year SMALLINT NOT NULL,
    isbn VARCHAR(17) NOT NULL UNIQUE,
    author_id INT NOT NULL,
    rating DECIMAL(4,2),
    status VARCHAR(20) NOT NULL DEFAULT 'unrated',

    CONSTRAINT chk_books_published_year
    CHECK (published_year BETWEEN 1450 AND 2100)
);


DESCRIBE books;


INSERT INTO books
(title, published_year, isbn, author_id, rating)
VALUES
('The Blue Umbrella', 1980, '9788186939568', 1, 8.50);



INSERT INTO books
(title, published_year, isbn, author_id, rating)
VALUES
('Wings of Fire', 1999, '9788173711466', 1, 9.00);



SELECT * FROM books;

SELECT title, status
FROM books;


CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    discount_price DECIMAL(10,2) NOT NULL,

    CONSTRAINT chk_discount_price
    CHECK (discount_price < price)
);



INSERT INTO products
(product_name, price, discount_price)
VALUES
('Laptop', 50000.00, 45000.00);


SELECT * FROM products;

