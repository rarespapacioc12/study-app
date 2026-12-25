COLUMN table_name FORMAT A20
COLUMN constraint_name FORMAT A25
COLUMN message FORMAT A190
SET ERRORLOGGING ON
DEFINE p_cod = 206
@/w/code/l3-stergere.sql
SELECT COUNT(*) AS linii FROM emp_pnu;
DEFINE p_cod = 200
SET TERMOUT OFF
@/w/code/l3-stergere.sql
SET TERMOUT ON
-- numele constrangerii depinde de ordinea verificarii, deci afisam doar inceputul mesajului
SELECT SUBSTR(message, 1, 31) AS message FROM sperrorlog;
PROMPT unde apare angajatul 200:
SELECT (SELECT COUNT(*) FROM emp_pnu WHERE manager_id = 200) AS subalterni,
       (SELECT COUNT(*) FROM dep_pnu WHERE manager_id = 200) AS departamente,
       (SELECT COUNT(*) FROM istoric_pnu WHERE employee_id = 200) AS istoric,
       (SELECT COUNT(*) FROM lucreaza_pnu WHERE employee_id = 200) AS proiecte
FROM dual;
