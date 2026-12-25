-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SPOOL OFF
@/w/code/l8-stiva.sql
@/w/code/l8-jurnal.sql
SPOOL /tmp/&_USER..txt
@/w/code/l8-mutare.sql
SHOW ERRORS
EXEC muta_angajat_pnu(999, 50)
EXEC muta_angajat_pnu(141, 80)
SELECT employee_id, department_id FROM emp_pnu WHERE employee_id = 141;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
