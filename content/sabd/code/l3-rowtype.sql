-- #region solutie
DECLARE
  v_emp emp_pnu%ROWTYPE;
BEGIN
  v_emp.employee_id   := 400;
  v_emp.last_name     := 'Ionescu';
  v_emp.email         := 'IONESCU400';
  v_emp.hire_date     := DATE '2024-01-15';
  v_emp.job_id        := 'IT_PROG';
  v_emp.salary        := 5000;
  v_emp.department_id := 60;
  INSERT INTO emp_pnu VALUES v_emp;
  v_emp.salary := 5500;
  UPDATE emp_pnu SET ROW = v_emp WHERE employee_id = 400;
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linie actualizata');
END;
/
SELECT last_name, salary, department_id FROM emp_pnu WHERE employee_id = 400;
SELECT column_name FROM user_tab_columns
WHERE  table_name = 'EMP_PNU' AND nullable = 'N' ORDER BY column_id;
ROLLBACK;
-- #endregion
