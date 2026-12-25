-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l8-propagare.sql
PROMPT Pentru comparatie, subbloc cu handler pentru e2:
DECLARE
  e2 EXCEPTION;
BEGIN
  BEGIN
    RAISE e2;
  EXCEPTION
    WHEN e2 THEN DBMS_OUTPUT.PUT_LINE('subbloc: handler e2');
  END;
  DBMS_OUTPUT.PUT_LINE('exterior: dupa subbloc');
END;
/
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
