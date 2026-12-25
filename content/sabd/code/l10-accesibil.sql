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
  FUNCTION get_emp (p_emp_id IN emp_pnu.employee_id%TYPE) RETURN emp_pnu%ROWTYPE;
  FUNCTION get_emp (p_nume_familie IN emp_pnu.last_name%TYPE) RETURN emp_pnu%ROWTYPE;
  PROCEDURE print_employee (p_rec IN emp_pnu%ROWTYPE);
  FUNCTION nume_job (p_job IN jobs_pnu.job_id%TYPE) RETURN jobs_pnu.job_title%TYPE;
  FUNCTION valid_deptid (p_dep IN dep_pnu.department_id%TYPE) RETURN BOOLEAN;
  PROCEDURE init_dept;
  PROCEDURE sterge_toti (p_dep IN emp_pnu.department_id%TYPE)
    ACCESSIBLE BY (PACKAGE aplicatie_pnu);
END emp_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY emp_pkg_pnu AS
  TYPE t_dep IS TABLE OF BOOLEAN INDEX BY PLS_INTEGER;
  g_dep t_dep;                             -- privat: codurile departamentelor

  FUNCTION valid_job_id (p_job IN jobs_pnu.job_id%TYPE) RETURN BOOLEAN IS   -- privată
    v_nr NUMBER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM jobs_pnu WHERE job_id = p_job;
    RETURN v_nr = 1;
  END valid_job_id;

  PROCEDURE init_dept IS
  BEGIN
    g_dep.DELETE;
    FOR r IN (SELECT department_id FROM dep_pnu) LOOP
      g_dep(r.department_id) := TRUE;
    END LOOP;
  END init_dept;

  FUNCTION valid_deptid (p_dep IN dep_pnu.department_id%TYPE) RETURN BOOLEAN IS
  BEGIN
    RETURN g_dep.EXISTS(p_dep);            -- fără SQL
  END valid_deptid;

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
    IF NOT valid_deptid(p_dept) THEN
      RAISE_APPLICATION_ERROR(-20323, 'departament invalid: ' || p_dept);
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

  FUNCTION get_emp (p_emp_id IN emp_pnu.employee_id%TYPE) RETURN emp_pnu%ROWTYPE IS
    v_rec emp_pnu%ROWTYPE;
  BEGIN
    SELECT * INTO v_rec FROM emp_pnu WHERE employee_id = p_emp_id;
    RETURN v_rec;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20322, 'angajat inexistent: ' || p_emp_id);
  END get_emp;

  FUNCTION get_emp (p_nume_familie IN emp_pnu.last_name%TYPE) RETURN emp_pnu%ROWTYPE IS
    v_rec emp_pnu%ROWTYPE;
  BEGIN
    SELECT * INTO v_rec FROM emp_pnu WHERE last_name = p_nume_familie;
    RETURN v_rec;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20322, 'angajat inexistent: ' || p_nume_familie);
    WHEN TOO_MANY_ROWS THEN
      RAISE_APPLICATION_ERROR(-20324, 'nume ambiguu: ' || p_nume_familie);
  END get_emp;

  PROCEDURE print_employee (p_rec IN emp_pnu%ROWTYPE) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_rec.department_id || ' ' || p_rec.employee_id || ' ' || p_rec.first_name || ' '
                         || p_rec.last_name || ' ' || p_rec.job_id || ' ' || p_rec.salary);
  END print_employee;

  FUNCTION nume_job (p_job IN jobs_pnu.job_id%TYPE) RETURN jobs_pnu.job_title%TYPE IS
    v_titlu jobs_pnu.job_title%TYPE;
  BEGIN
    SELECT job_title INTO v_titlu FROM jobs_pnu WHERE job_id = p_job;
    RETURN v_titlu;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN RETURN NULL;
  END nume_job;

  PROCEDURE sterge_toti (p_dep IN emp_pnu.department_id%TYPE)
    ACCESSIBLE BY (PACKAGE aplicatie_pnu) IS
  BEGIN
    DELETE FROM emp_pnu WHERE department_id = p_dep;
    DBMS_OUTPUT.PUT_LINE('stersi: ' || SQL%ROWCOUNT);
  END sterge_toti;
BEGIN
  init_dept;                               -- inițializare: o dată pe sesiune
END emp_pkg_pnu;
/
CREATE OR REPLACE PACKAGE aplicatie_pnu AS
  PROCEDURE goleste (p_dep IN emp_pnu.department_id%TYPE);
END aplicatie_pnu;
/
CREATE OR REPLACE PACKAGE BODY aplicatie_pnu AS
  PROCEDURE goleste (p_dep IN emp_pnu.department_id%TYPE) IS
  BEGIN
    emp_pkg_pnu.sterge_toti(p_dep);
  END goleste;
END aplicatie_pnu;
/
-- 205 conduce departamentul 110: cheia externă din dep_pnu ar opri ștergerea
UPDATE dep_pnu SET manager_id = NULL WHERE manager_id = 205;
EXEC aplicatie_pnu.goleste(110)
ROLLBACK;
-- din alt loc: eroare la compilare
BEGIN
  emp_pkg_pnu.sterge_toti(110);
END;
/
-- #endregion
