USE mfg_cp_01;

DESCRIBE item;

DESCRIBE bom_line;

SHOW CREATE TABLE bom_line;


SELECT
    CONSTRAINT_NAME,
    CONSTRAINT_TYPE
FROM information_schema.TABLE_CONSTRAINTS
WHERE TABLE_SCHEMA = 'mfg_cp_01'
AND TABLE_NAME = 'bom_line';

select * from item;

show tables;

desc bom_line;
desc exception;
desc inventory;
desc item;
desc mps_line;
desc mrp_run;
desc requirement;