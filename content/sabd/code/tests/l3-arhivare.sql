@/w/code/l3-arhivare.sql
COLUMN last_name FORMAT A12
SELECT employee_id, last_name, job_id, salary, NVL2(leavedate, 'da', 'nu') AS plecat FROM retired_emps_pnu;
PROMPT ordine gresita, doua coloane de acelasi fel schimbate intre ele (employee_id si manager_id):
DECLARE
  v_r retired_emps_pnu%ROWTYPE;
BEGIN
  SELECT manager_id, last_name, job_id, employee_id, hire_date, NULL, salary, commission_pct, department_id
  INTO   v_r FROM emp_pnu WHERE employee_id = 124;
  DBMS_OUTPUT.PUT_LINE('employee_id = ' || v_r.employee_id || ', manager_id = ' || v_r.manager_id);
END;
/
