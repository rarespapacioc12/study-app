@/w/code/l4-loturi.sql
PROMPT Varianta gresita, cu EXIT WHEN c%NOTFOUND imediat dupa FETCH:
DECLARE
  CURSOR c IS SELECT employee_id FROM emp_pnu;
  TYPE t IS TABLE OF c%ROWTYPE; v t; n PLS_INTEGER := 0;
BEGIN
  OPEN c;
  LOOP FETCH c BULK COLLECT INTO v LIMIT 20; EXIT WHEN c%NOTFOUND; n := n + v.COUNT; END LOOP;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('Linii prelucrate: ' || n);
END;
/
