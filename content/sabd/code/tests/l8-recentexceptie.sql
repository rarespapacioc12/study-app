-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
DEFINE p_cod = 50
@/w/code/l8-recentexceptie.sql
DEFINE p_cod = 80
@/w/code/l8-recentexceptie.sql
DEFINE p_cod = 999
@/w/code/l8-recentexceptie.sql
COLUMN mesaj FORMAT A60
SELECT cod, mesaj FROM erori_pnu ORDER BY mesaj;
ROLLBACK;
PROMPT Testul SQL%ROWCOUNT de dupa SELECT INTO nu este atins:
DECLARE
  v_nume emp_pnu.last_name%TYPE;
BEGIN
  SELECT last_name INTO v_nume FROM emp_pnu WHERE department_id = 999;
  IF SQL%ROWCOUNT <> 1 THEN
    DBMS_OUTPUT.PUT_LINE('test atins');
  END IF;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('NO_DATA_FOUND inainte de test; SQL%ROWCOUNT = ' || SQL%ROWCOUNT);
END;
/
BEGIN
  FOR r IN (SELECT 1 FROM dual) LOOP NULL; END LOOP;
  DECLARE
    v_nume emp_pnu.last_name%TYPE;
  BEGIN
    SELECT last_name INTO v_nume FROM emp_pnu WHERE department_id = 50;
  EXCEPTION
    WHEN TOO_MANY_ROWS THEN
      DBMS_OUTPUT.PUT_LINE('TOO_MANY_ROWS inainte de test; SQL%ROWCOUNT = ' || SQL%ROWCOUNT);
  END;
END;
/
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
