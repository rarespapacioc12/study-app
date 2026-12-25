-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
SPOOL OFF
@/w/code/l10-cachedep.sql
SPOOL /tmp/&_USER..txt
@/w/code/l10-cacheinvechit.sql
PROMPT Dupa ROLLBACK departamentul nu mai exista, dar tabloul il are inca:
BEGIN
  DBMS_OUTPUT.PUT_LINE('valid_deptid(400): ' || CASE WHEN emp_pkg_pnu.valid_deptid(400) THEN 'TRUE' ELSE 'FALSE' END);
  emp_pkg_pnu.add_emp('Ana', 'Pop', 'APOP', p_dept => 400);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
