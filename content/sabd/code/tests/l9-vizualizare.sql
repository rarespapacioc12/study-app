-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-vizualizare.sql
SELECT COUNT(*) AS linii FROM view_emp_pnu;
PROMPT Ce coloane se pot modifica direct prin vizualizare:
COLUMN column_name FORMAT A20
SELECT column_name, updatable FROM user_updatable_columns WHERE table_name = 'VIEW_EMP_PNU';
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
