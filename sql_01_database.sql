CREATE DATABASE mrp;
USE mrp
CREATE TABLE mrp.items (
    item_id INT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    item_type VARCHAR(30),
    unit_price NUMERIC(10,2),
    quantity INT,
    supplier_name VARCHAR(100)
);

INSERT INTO mrp.items
(item_id, item_name, item_type, unit_price, quantity, supplier_name)
VALUES
(1, 'Bicycle Frame', 'Raw Material', 1500.00, 20, 'ABC Suppliers'),
(2, 'Wheel', 'Raw Material', 800.00, 40, 'XYZ Traders'),
(3, 'Tyre', 'Raw Material', 500.00, 40, 'Speed Parts'),
(4, 'Handlebar', 'Raw Material', 300.00, 20, 'ABC Suppliers'),
(5, 'Seat', 'Raw Material', 400.00, 20, 'Comfort Parts'),
(6, 'Brake Set', 'Raw Material', 600.00, 20, 'SafeRide Suppliers'),
(7, 'Chain', 'Raw Material', 250.00, 20, 'XYZ Traders'),
(8, 'Mountain Bicycle', 'Finished Product', 12000.00, 0, 'Internal Production'),
(9, 'Road Bicycle', 'Finished Product', 15000.00, 0, 'Internal Production'),
(10, 'City Bicycle', 'Finished Product', 10000.00, 0, 'Internal Production');

SELECT * FROM mrp.items;

SELECT *
FROM mrp.items
WHERE item_type = 'Raw Material';

SELECT item_name, quantity
FROM mrp.items
WHERE quantity < 25;

SELECT *
FROM mrp.items
WHERE supplier_name = 'ABC Suppliers';

SELECT item_name, unit_price
FROM mrp.items
ORDER BY unit_price DESC;

SELECT item_name, unit_price
FROM mrp.items
WHERE unit_price > 500;

SELECT
    SUM(unit_price * quantity) AS total_inventory_value
FROM mrp.items
WHERE item_type = 'Raw Material';

SELECT COUNT(*) AS total_items
FROM mrp.items;

SELECT SUM(quantity) AS total_stock
FROM mrp.items
WHERE item_type = 'Raw Material';

SELECT AVG(unit_price) AS average_material_price
FROM mrp.items
WHERE item_type = 'Raw Material';

SELECT
    supplier_name,
    COUNT(*) AS total_items
FROM mrp.items
GROUP BY supplier_name
ORDER BY total_items DESC;

