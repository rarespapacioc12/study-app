-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN ora_err_mesg$ FORMAT A250
COLUMN employee_id FORMAT A12
COLUMN ora_err_tag$ FORMAT A12
@/w/code/l8-logerrors.sql
SELECT COUNT(*) AS angajati FROM emp_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
