-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-contor.sql
SPOOL OFF
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l10-contor.b.inc >> /tmp/&_USER..txt
SPOOL /tmp/&_USER..txt APPEND
EXEC DBMS_OUTPUT.PUT_LINE('sesiunea A: ' || verif_pkg_pnu.nr_apeluri)
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
