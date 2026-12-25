DEFINE p_n = 0
@/w/code/l2-factorial.sql
DEFINE p_n = 5
@/w/code/l2-factorial.sql
DEFINE p_n = 12
@/w/code/l2-factorial.sql
DEFINE p_n = 13
@/w/code/l2-factorial.sql
PROMPT NUMBER, 83 si 84:
DECLARE
  v_fact NUMBER := 1;
BEGIN
  FOR k IN 1..83 LOOP v_fact := v_fact * k; END LOOP;
  DBMS_OUTPUT.PUT_LINE('83! = ' || TO_CHAR(v_fact, 'FM9.99EEEE'));
  v_fact := v_fact * 84;
  DBMS_OUTPUT.PUT_LINE('84! = ' || v_fact);
END;
/
PROMPT NUMBER(38), 33 si 34:
DECLARE
  v_fact NUMBER(38) := 1;
BEGIN
  FOR k IN 1..34 LOOP
    v_fact := v_fact * k;
    IF k = 33 THEN DBMS_OUTPUT.PUT_LINE('33! incape'); END IF;
  END LOOP;
END;
/
