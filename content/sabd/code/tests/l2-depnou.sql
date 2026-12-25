COLUMN message FORMAT A190
SET ERRORLOGGING ON
@/w/code/l2-maxdep.sql
DEFINE p_nume = Cercetare
@/w/code/l2-depnou.sql
PROMPT a doua rulare, cu aceeasi valoare in g_max_dep:
SET TERMOUT OFF
@/w/code/l2-depnou.sql
SET TERMOUT ON
SELECT SUBSTR(REPLACE(message, USER || '.'), 1, 60) AS message FROM sperrorlog;
SELECT COUNT(*) AS linii_280 FROM dep_pnu WHERE department_id = 280;
ROLLBACK;
