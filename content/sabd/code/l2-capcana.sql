-- #region solutie
-- blocul gresit
DECLARE
  hire_date   employees.hire_date%TYPE;
  employee_id employees.employee_id%TYPE := 176;
BEGIN
  SELECT hire_date INTO hire_date
  FROM   employees
  WHERE  employee_id = employee_id;
END;
/
-- 1. prefix v_
DECLARE
  v_hire_date   employees.hire_date%TYPE;
  v_employee_id employees.employee_id%TYPE := 176;
BEGIN
  SELECT hire_date INTO v_hire_date
  FROM   employees
  WHERE  employee_id = v_employee_id;
  DBMS_OUTPUT.PUT_LINE('prefix: ' || TO_CHAR(v_hire_date, 'DD-MM-YYYY'));
END;
/
-- 2. calificare cu eticheta
<<bloc>>
DECLARE
  hire_date   employees.hire_date%TYPE;
  employee_id employees.employee_id%TYPE := 176;
BEGIN
  SELECT hire_date INTO bloc.hire_date
  FROM   employees
  WHERE  employee_id = bloc.employee_id;
  DBMS_OUTPUT.PUT_LINE('eticheta: ' || TO_CHAR(hire_date, 'DD-MM-YYYY'));
END bloc;
/
-- #endregion
