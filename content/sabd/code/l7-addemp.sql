-- Lab 7, 3.4: functie BOOLEAN si procedura cu valori implicite
-- #region solutie
CREATE OR REPLACE FUNCTION valid_deptid_pnu (p_dep IN dep_pnu.department_id%TYPE)
  RETURN BOOLEAN IS
  v_nr PLS_INTEGER;
BEGIN
  SELECT COUNT(*) INTO v_nr FROM dep_pnu WHERE department_id = p_dep;
  RETURN v_nr > 0;
END valid_deptid_pnu;
/
CREATE OR REPLACE PROCEDURE add_emp_pnu (
  p_fname   IN emp_pnu.first_name%TYPE,
  p_lname   IN emp_pnu.last_name%TYPE,
  p_email   IN emp_pnu.email%TYPE,
  p_job     IN emp_pnu.job_id%TYPE         DEFAULT 'SA_REP',
  p_mgr     IN emp_pnu.manager_id%TYPE     DEFAULT 145,
  p_sal     IN emp_pnu.salary%TYPE         DEFAULT 1000,
  p_comm    IN emp_pnu.commission_pct%TYPE DEFAULT 0,
  p_dept_id IN emp_pnu.department_id%TYPE  DEFAULT 30) IS
BEGIN
  IF valid_deptid_pnu(p_dept_id) THEN
    INSERT INTO emp_pnu (employee_id, first_name, last_name, email, hire_date,
                         job_id, manager_id, salary, commission_pct, department_id)
    VALUES (emp_seq_pnu.NEXTVAL, p_fname, p_lname, p_email, TRUNC(SYSDATE),
            p_job, p_mgr, p_sal, p_comm, p_dept_id);
  ELSE
    DBMS_OUTPUT.PUT_LINE('Departament invalid: ' || p_dept_id);
  END IF;
END add_emp_pnu;
/
BEGIN
  add_emp_pnu(p_lname => 'Pop', p_fname => 'Ana', p_email => 'APOP', p_dept_id => 15);   -- (a)
  add_emp_pnu(p_lname => 'Pop', p_fname => 'Ana', p_email => 'APOP', p_dept_id => 80);   -- (b)
  add_emp_pnu('Dan', 'Rusu', 'DRUSU', 'IT_PROG', 103, 5000, NULL, 60);                   -- (c)
END;
/
SELECT employee_id, last_name, email, job_id, manager_id, salary, commission_pct, department_id
FROM   emp_pnu WHERE employee_id >= 1000 ORDER BY employee_id;
ROLLBACK;
-- #endregion
