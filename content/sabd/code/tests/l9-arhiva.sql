-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-arhiva.sql
PROMPT O stergere respinsa de o cheie externa este si ea arhivata:
DELETE FROM emp_pnu WHERE employee_id = 100;
SELECT employee_id, last_name FROM emp_arhiva_pnu ORDER BY 1;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
