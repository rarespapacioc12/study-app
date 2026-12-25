@/w/code/l4-temporar.sql
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l4-temporar.b.inc
SELECT COUNT(*) AS sesiunea_a FROM temp_table_pnu;
PROMPT ON COMMIT DELETE ROWS:
CREATE GLOBAL TEMPORARY TABLE temp_del_pnu (id NUMBER) ON COMMIT DELETE ROWS;
INSERT INTO temp_del_pnu SELECT LEVEL FROM dual CONNECT BY LEVEL <= 500;
SELECT COUNT(*) AS inainte_de_commit FROM temp_del_pnu;
COMMIT;
SELECT COUNT(*) AS dupa_commit FROM temp_del_pnu;
