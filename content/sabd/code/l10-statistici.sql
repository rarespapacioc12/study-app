-- #region solutie
CREATE OR REPLACE PACKAGE stat_pkg_pnu AS
  FUNCTION nr_ang (p_dep IN emp_pnu.department_id%TYPE) RETURN NUMBER;
  FUNCTION sal_mediu (p_job IN emp_pnu.job_id%TYPE) RETURN NUMBER;
  FUNCTION vechime_medie (p_dep IN emp_pnu.department_id%TYPE, p_la IN DATE DEFAULT SYSDATE) RETURN NUMBER;
  PROCEDURE raport (p_dep IN emp_pnu.department_id%TYPE, p_la IN DATE DEFAULT SYSDATE);
END stat_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY stat_pkg_pnu AS
  FUNCTION nr_ang (p_dep IN emp_pnu.department_id%TYPE) RETURN NUMBER IS
    v_nr NUMBER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE department_id = p_dep;
    RETURN v_nr;
  END nr_ang;

  FUNCTION sal_mediu (p_job IN emp_pnu.job_id%TYPE) RETURN NUMBER IS
    v_medie NUMBER;
  BEGIN
    SELECT ROUND(AVG(salary), 2) INTO v_medie FROM emp_pnu WHERE job_id = p_job;
    RETURN v_medie;
  END sal_mediu;

  FUNCTION vechime_medie (p_dep IN emp_pnu.department_id%TYPE, p_la IN DATE DEFAULT SYSDATE) RETURN NUMBER IS
    v_ani NUMBER;
  BEGIN
    SELECT ROUND(AVG(MONTHS_BETWEEN(p_la, hire_date) / 12), 1) INTO v_ani
    FROM   emp_pnu
    WHERE  department_id = p_dep;
    RETURN v_ani;
  END vechime_medie;

  PROCEDURE raport (p_dep IN emp_pnu.department_id%TYPE, p_la IN DATE DEFAULT SYSDATE) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE('departamentul ' || p_dep || ': ' || nr_ang(p_dep)
                         || ' angajati, vechime medie ' || vechime_medie(p_dep, p_la) || ' ani');
    FOR r IN (SELECT DISTINCT job_id FROM emp_pnu WHERE department_id = p_dep ORDER BY job_id) LOOP
      DBMS_OUTPUT.PUT_LINE('  ' || r.job_id || ': salariu mediu ' || sal_mediu(r.job_id));
    END LOOP;
  END raport;
END stat_pkg_pnu;
/
EXEC stat_pkg_pnu.raport(50, DATE '2001-01-01')
SELECT department_id, stat_pkg_pnu.nr_ang(department_id) AS nr
FROM   dep_pnu
WHERE  department_id <= 60
ORDER BY department_id;
-- #endregion
