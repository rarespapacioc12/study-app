-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SPOOL OFF
@/w/code/l8-stiva.sql
@/w/code/l8-jurnal.sql
@/w/code/l8-mutare.sql
SPOOL /tmp/&_USER..txt
COLUMN mesaj FORMAT A60
@/w/code/l8-mutareapel.sql
SELECT COUNT(*) AS jurnal_dupa_rollback FROM jurnal_erori_pnu WHERE unitate = 'MUTA_ANGAJAT_PNU';
SELECT department_id FROM emp_pnu WHERE employee_id = 141;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
