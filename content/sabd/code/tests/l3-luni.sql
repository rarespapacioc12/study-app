@/w/code/l3-luni.sql
PROMPT DELETE(3) pe vector:
DECLARE
  TYPE t_luni IS VARRAY(12) OF VARCHAR2(12);
  v_luni t_luni := t_luni('ianuarie', 'februarie', 'martie', 'aprilie');
BEGIN
  v_luni.DELETE(3);
END;
/
