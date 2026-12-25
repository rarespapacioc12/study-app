COLUMN column_name FORMAT A20
COLUMN last_name FORMAT A12
@/w/code/l3-rowtype.sql
PROMPT fara campurile obligatorii:
DECLARE
  v_emp emp_pnu%ROWTYPE;
BEGIN
  v_emp.employee_id := 400;
  INSERT INTO emp_pnu VALUES v_emp;
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(REPLACE(SQLERRM, '"' || USER || '".'));
END;
/
