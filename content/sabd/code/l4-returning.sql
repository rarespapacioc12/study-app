-- #region solutie
DECLARE
  TYPE t_coduri  IS TABLE OF emp_pnu.employee_id%TYPE;
  TYPE t_salarii IS TABLE OF emp_pnu.salary%TYPE;
  v_coduri  t_coduri;
  v_salarii t_salarii;
BEGIN
  UPDATE emp_pnu
  SET    salary = salary * 1.05
  WHERE  department_id = 90
  RETURNING employee_id, salary BULK COLLECT INTO v_coduri, v_salarii;
  FOR i IN 1..v_coduri.COUNT LOOP
    DBMS_OUTPUT.PUT_LINE(v_coduri(i) || ': ' || v_salarii(i));
  END LOOP;
END;
/
ROLLBACK;
-- #endregion
