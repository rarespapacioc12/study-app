-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SPOOL OFF
@/w/code/l8-stiva.sql
@/w/code/l8-jurnal.sql
SPOOL /tmp/&_USER..txt
COLUMN unitate FORMAT A40
@/w/code/l8-marirepelinii.sql
SELECT COUNT(*) AS in_50, SUM(salary) AS total FROM emp_pnu WHERE department_id = 50;
SELECT COUNT(*) AS in_jurnal FROM jurnal_erori_pnu WHERE unitate LIKE 'marire%';
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
