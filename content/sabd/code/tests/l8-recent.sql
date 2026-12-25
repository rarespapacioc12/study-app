-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
DEFINE p_cod = 50
@/w/code/l8-recent.sql
DEFINE p_cod = 80
@/w/code/l8-recent.sql
DEFINE p_cod = 999
@/w/code/l8-recent.sql
COLUMN mesaj FORMAT A60
SELECT cod, mesaj FROM erori_pnu ORDER BY cod;
PROMPT Cine sunt cei doi din departamentul 80:
SELECT last_name, hire_date FROM emp_pnu WHERE department_id = 80 AND hire_date = DATE '2000-04-21' ORDER BY 1;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
