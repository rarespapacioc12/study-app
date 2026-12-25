@/w/code/l3-totaljob.sql
PROMPT cheie absenta:
DECLARE
  TYPE t_total IS TABLE OF NUMBER INDEX BY VARCHAR2(10);
  v_tot t_total;
BEGIN
  DBMS_OUTPUT.PUT_LINE(v_tot('XYZ'));
END;
/
