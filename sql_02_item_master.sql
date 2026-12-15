CREATE TABLE mrp.item_master (
    item_id VARCHAR(20) PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    item_type VARCHAR(30) NOT NULL,
    make_or_buy VARCHAR(10) NOT NULL,
    uom VARCHAR(10) NOT NULL,
    lead_time_days INTEGER NOT NULL,
    safety_stock NUMERIC(12,2) DEFAULT 0,
    lot_size_rule VARCHAR(10) NOT NULL,
    foq_qty NUMERIC(12,2),
    moq NUMERIC(12,2) DEFAULT 0,
    unit_cost NUMERIC(12,2) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

SELECT *
FROM mrp.item_master;

INSERT INTO mrp.item_master
(
    item_id,
    item_name,
    item_type,
    make_or_buy,
    uom,
    lead_time_days,
    safety_stock,
    lot_size_rule,
    foq_qty,
    moq,
    unit_cost,
    is_active
)
VALUES
('RM001', 'Bicycle Frame', 'RAW_MATERIAL', 'BUY', 'PCS', 7, 5, 'FOQ', 50, 10, 1500, TRUE),

('RM002', 'Wheel', 'RAW_MATERIAL', 'BUY', 'PCS', 5, 10, 'L4L', NULL, 5, 800, TRUE),

('RM003', 'Tyre', 'RAW_MATERIAL', 'BUY', 'PCS', 6, 10, 'L4L', NULL, 5, 500, TRUE),

('RM004', 'Handlebar', 'RAW_MATERIAL', 'BUY', 'PCS', 4, 5, 'L4L', NULL, 5, 300, TRUE),

('RM005', 'Seat', 'RAW_MATERIAL', 'BUY', 'PCS', 5, 5, 'POQ', NULL, 10, 400, TRUE),

('RM006', 'Brake Set', 'RAW_MATERIAL', 'BUY', 'SET', 8, 5, 'L4L', NULL, 2, 600, TRUE),

('RM007', 'Chain', 'RAW_MATERIAL', 'BUY', 'PCS', 4, 5, 'L4L', NULL, 5, 250, TRUE),

('FG001', 'Mountain Bicycle', 'FINISHED_GOOD', 'MAKE', 'PCS', 3, 2, 'L4L', NULL, 1, 12000, TRUE),

('FG002', 'Road Bicycle', 'FINISHED_GOOD', 'MAKE', 'PCS', 3, 2, 'L4L', NULL, 1, 15000, TRUE),

('FG003', 'City Bicycle', 'FINISHED_GOOD', 'MAKE', 'PCS', 3, 2, 'L4L', NULL, 1, 10000, TRUE);

SELECT *
FROM mrp.item_master;

SELECT *
FROM mrp.item_master
WHERE item_type = 'RAW_MATERIAL';

SELECT *
FROM mrp.item_master
WHERE item_type = 'FINISHED_GOOD';

SELECT item_id, item_name, make_or_buy
FROM mrp.item_master
WHERE make_or_buy = 'BUY';

SELECT item_name, lead_time_days
FROM mrp.item_master
WHERE lead_time_days > 5;

SELECT item_name, safety_stock
FROM mrp.item_master
WHERE safety_stock >= 5;

SELECT item_name, unit_cost
FROM mrp.item_master
ORDER BY unit_cost DESC;

SELECT item_id, item_name, foq_qty
FROM mrp.item_master
WHERE lot_size_rule = 'FOQ';

SELECT
    item_type,
    COUNT(*) AS total_items
FROM mrp.item_master
GROUP BY item_type;

UPDATE mrp.item_master
SET unit_cost = 1650
WHERE item_id = 'RM001';

SELECT item_id, item_name, unit_cost
FROM mrp.item_master
WHERE item_id = 'RM001';

UPDATE mrp.item_master
SET lead_time_days = 7
WHERE item_id = 'RM002';

INSERT INTO mrp.item_master
(
    item_id,
    item_name,
    item_type,
    make_or_buy,
    uom,
    lead_time_days,
    safety_stock,
    lot_size_rule,
    foq_qty,
    moq,
    unit_cost,
    is_active
)
VALUES
(
    'RM008',
    'Pedal',
    'RAW_MATERIAL',
    'BUY',
    'PCS',
    6,
    5,
    'L4L',
    NULL,
    5,
    350,
    TRUE
);

SELECT *
FROM mrp.item_master
WHERE item_id = 'RM008';

SELECT
    SUM(unit_cost) AS total_material_cost
FROM mrp.item_master
WHERE item_type = 'RAW_MATERIAL';

SELECT
    AVG(lead_time_days) AS average_lead_time
FROM mrp.item_master
WHERE make_or_buy = 'BUY';

SELECT item_name, unit_cost
FROM mrp.item_master
WHERE item_type = 'RAW_MATERIAL'
ORDER BY unit_cost DESC
LIMIT 1;

SELECT item_id, item_name, lead_time_days
FROM mrp.item_master
WHERE lead_time_days >= 6
ORDER BY lead_time_days DESC;

SELECT
    item_type,
    SUM(unit_cost) AS total_unit_cost,
    AVG(unit_cost) AS average_unit_cost
FROM mrp.item_master
GROUP BY item_type;
