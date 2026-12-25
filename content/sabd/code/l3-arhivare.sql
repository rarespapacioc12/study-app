-- #region solutie
DECLARE
  v_r retired_emps_pnu%ROWTYPE;
BEGIN
  SELECT employee_id, last_name, job_id, manager_id, hire_date, NULL,
         salary, commission_pct, department_id
  INTO   v_r
  FROM   emp_pnu
  WHERE  employee_id = 124;
  INSERT INTO retired_emps_pnu VALUES v_r;
  v_r.leavedate := CURRENT_DATE;
  UPDATE retired_emps_pnu SET ROW = v_r WHERE employee_id = v_r.employee_id;
  COMMIT;
END;
/
-- #endregion
