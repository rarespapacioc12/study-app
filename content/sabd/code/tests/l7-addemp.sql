SET NULL (null)
@/w/code/l7-addemp.sql
SET NULL ''
SELECT COUNT(*) AS dupa_rollback FROM emp_pnu WHERE employee_id >= 1000;
BEGIN
  add_emp_pnu('Ion', 'Ene', 'IENE');
  FOR r IN (SELECT * FROM emp_pnu WHERE employee_id >= 1000) LOOP
    DBMS_OUTPUT.PUT_LINE('Implicite: ' || r.job_id || ' ' || r.manager_id || ' ' || r.salary || ' ' || r.commission_pct || ' ' || r.department_id ||
      ', angajat azi: ' || CASE WHEN r.hire_date = TRUNC(SYSDATE) THEN 'da' ELSE 'nu' END || ', cod ' || r.employee_id);
  END LOOP;
  ROLLBACK;
END;
/
