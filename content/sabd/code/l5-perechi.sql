-- #region solutie
DECLARE
  CURSOR c_perechi IS
    SELECT DISTINCT department_id, job_id
    FROM   employees
    WHERE  department_id IS NOT NULL;
  CURSOR c_ang (p_dep employees.department_id%TYPE, p_job employees.job_id%TYPE) IS
    SELECT employee_id
    FROM   employees
    WHERE  department_id = p_dep AND job_id = p_job;
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR p IN c_perechi LOOP
    FOR a IN c_ang(p_job => p.job_id, p_dep => p.department_id) LOOP    -- prin nume, în orice ordine
      INSERT INTO mesaje_pnu VALUES (p.department_id || '-' || p.job_id || '-' || a.employee_id);
      v_nr := v_nr + SQL%ROWCOUNT;
    END LOOP;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Linii inserate: ' || v_nr);
END;
/
SELECT rezultate FROM mesaje_pnu ORDER BY rezultate;
DELETE FROM mesaje_pnu;
-- #endregion
