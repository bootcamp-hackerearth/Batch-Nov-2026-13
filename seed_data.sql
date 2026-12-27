
USE mrp_db;

-- 1. Insert items
INSERT INTO item
(item_id, description, make_or_buy, lot_size_rule,
 foq_qty, poq_periods, lead_time_days,
 safety_stock, moq, unit_cost, low_level_code)
VALUES
('FG001', 'Finished Product 1', 'make', 'L4L',
 NULL, NULL, 0, 0, 0, 100, 0),
('FG002', 'Finished Product 2', 'make', 'L4L',
 NULL, NULL, 0, 0, 0, 150, 0),
('RM001', 'Raw Material 1', 'buy', 'FOQ',
 50, NULL, 7, 10, 0, 20, 1),
('RM002', 'Raw Material 2', 'buy', 'L4L',
 NULL, NULL, 7, 5, 0, 15, 1),
('RM003', 'Raw Material 3', 'buy', 'POQ',
 NULL, 2, 14, 5, 0, 25, 1);

-- 2. Insert BOM relationships
INSERT INTO bom_line
(parent_item, child_item, qty_per, scrap_pct,
 operation_seq, effective_from, effective_to)
VALUES
('FG001', 'RM001', 2, 5, 10, '2026-01-01', NULL),
('FG001', 'RM002', 1, 2, 20, '2026-01-01', NULL),
('FG002', 'RM002', 3, 0, 10, '2026-01-01', NULL),
('FG002', 'RM003', 2, 3, 20, '2026-01-01', NULL);

-- 3. Insert master production schedule
INSERT INTO mps_line
(item_id, week_start, quantity, source)
VALUES
('FG001', '2026-12-14', 100, 'forecast'),
('FG001', '2026-12-21', 80, 'sales order'),
('FG002', '2026-12-14', 60, 'forecast'),
('FG002', '2026-12-21', 40, 'sales order');

-- 4. Insert opening inventory
INSERT INTO inventory
(item_id, on_hand, scheduled_receipts, as_of)
VALUES
('FG001', 10, JSON_OBJECT(), '2026-12-15 00:00:00'),
('FG002', 5, JSON_OBJECT(), '2026-12-15 00:00:00'),
('RM001', 20, JSON_OBJECT(), '2026-12-15 00:00:00'),
('RM002', 15, JSON_OBJECT(), '2026-12-15 00:00:00'),
('RM003', 10, JSON_OBJECT(), '2026-12-15 00:00:00');
