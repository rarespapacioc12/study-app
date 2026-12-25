@/w/code/l3-stivacoada.sql
PROMPT coada golita cu DELETE, apoi un element nou:
DECLARE
  TYPE t_nr IS TABLE OF NUMBER;
  v t_nr := t_nr(1, 2);
BEGIN
  v.DELETE(1);
  v.DELETE(2);
  v.EXTEND;
  v(v.LAST) := 9;
  DBMS_OUTPUT.PUT_LINE('COUNT ' || v.COUNT || ', FIRST ' || v.FIRST || ', LAST ' || v.LAST);
END;
/
