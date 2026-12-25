-- #region solutie
CREATE OR REPLACE PACKAGE emp_pkg_pnu AS
  PROCEDURE add_emp (p_fname IN emp_pnu.first_name%TYPE,
                     p_lname IN emp_pnu.last_name%TYPE,
                     p_email IN emp_pnu.email%TYPE,
                     p_job   IN emp_pnu.job_id%TYPE         DEFAULT 'SA_REP',
                     p_mgr   IN emp_pnu.manager_id%TYPE     DEFAULT 145,
                     p_sal   IN emp_pnu.salary%TYPE         DEFAULT 1000,
                     p_comm  IN emp_pnu.commission_pct%TYPE DEFAULT 0,
                     p_dept  IN emp_pnu.department_id%TYPE  DEFAULT 30);
  PROCEDURE add_emp (p_nume    IN emp_pnu.last_name%TYPE,
                     p_prenume IN emp_pnu.first_name%TYPE,
                     p_job     IN emp_pnu.job_id%TYPE);
  PROCEDURE get_emp (p_id  IN  emp_pnu.employee_id%TYPE,
                     p_sal OUT emp_pnu.salary%TYPE,
                     p_job OUT emp_pnu.job_id%TYPE);
END emp_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY emp_pkg_pnu AS
  FUNCTION valid_job_id (p_job IN jobs_pnu.job_id%TYPE) RETURN BOOLEAN IS   -- privată
    v_nr NUMBER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM jobs_pnu WHERE job_id = p_job;
    RETURN v_nr = 1;
  END valid_job_id;

  PROCEDURE add_emp (p_fname IN emp_pnu.first_name%TYPE,
                     p_lname IN emp_pnu.last_name%TYPE,
                     p_email IN emp_pnu.email%TYPE,
                     p_job   IN emp_pnu.job_id%TYPE         DEFAULT 'SA_REP',
                     p_mgr   IN emp_pnu.manager_id%TYPE     DEFAULT 145,
                     p_sal   IN emp_pnu.salary%TYPE         DEFAULT 1000,
                     p_comm  IN emp_pnu.commission_pct%TYPE DEFAULT 0,
                     p_dept  IN emp_pnu.department_id%TYPE  DEFAULT 30) IS
  BEGIN
    IF NOT valid_job_id(p_job) THEN
      RAISE_APPLICATION_ERROR(-20320, 'job invalid: ' || p_job);
    END IF;
    INSERT INTO emp_pnu (employee_id, first_name, last_name, email, hire_date, job_id,
                         manager_id, salary, commission_pct, department_id)
    VALUES (emp_seq_pnu.NEXTVAL, p_fname, p_lname, p_email, TRUNC(SYSDATE), p_job,
            p_mgr, p_sal, p_comm, p_dept);
  EXCEPTION
    WHEN DUP_VAL_ON_INDEX THEN
      RAISE_APPLICATION_ERROR(-20321, 'e-mail duplicat: ' || p_email);
  END add_emp;

  PROCEDURE add_emp (p_nume    IN emp_pnu.last_name%TYPE,
                     p_prenume IN emp_pnu.first_name%TYPE,
                     p_job     IN emp_pnu.job_id%TYPE) IS
  BEGIN
    -- numele parametrilor aleg varianta inițială
    add_emp(p_fname => p_prenume,
            p_lname => p_nume,
            p_email => UPPER(SUBSTR(p_prenume, 1, 1) || SUBSTR(p_nume, 1, 7)),
            p_job   => p_job);
  END add_emp;

  PROCEDURE get_emp (p_id  IN  emp_pnu.employee_id%TYPE,
                     p_sal OUT emp_pnu.salary%TYPE,
                     p_job OUT emp_pnu.job_id%TYPE) IS
  BEGIN
    SELECT salary, job_id INTO p_sal, p_job FROM emp_pnu WHERE employee_id = p_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20322, 'angajat inexistent: ' || p_id);
  END get_emp;
END emp_pkg_pnu;
/
BEGIN
  emp_pkg_pnu.add_emp(p_nume => 'Ionescu', p_prenume => 'Ana', p_job => 'IT_PROG');
END;
/
SELECT first_name, last_name, email, job_id FROM emp_pnu WHERE email = 'AIONESCU';
ROLLBACK;
-- apelul pozițional cu trei șiruri este ambiguu
BEGIN
  emp_pkg_pnu.add_emp('Ionescu', 'Ana', 'IT_PROG');
END;
/
-- #endregion
