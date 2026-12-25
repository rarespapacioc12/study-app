DEFINE p_n = 10
@/w/code/l2-fibonacci.sql
DEFINE p_n = 1
@/w/code/l2-fibonacci.sql
DEFINE p_n = 30
@/w/code/l2-fibonacci.sql
PROMPT de la ce termen nu mai ajunge PLS_INTEGER:
DECLARE
  v_a NUMBER := 1; v_b NUMBER := 1; v_aux NUMBER; i PLS_INTEGER := 1;
BEGIN
  WHILE v_a <= 2147483647 LOOP
    v_aux := v_a + v_b; v_a := v_b; v_b := v_aux; i := i + 1;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('termenul ' || i || ' = ' || v_a);
END;
/
