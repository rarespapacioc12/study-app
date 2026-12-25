-- #region solutie
DECLARE
  CURSOR c_job IS
    SELECT job_id FROM jobs_pnu ORDER BY job_id;
  CURSOR c_ang (p_job jobs_pnu.job_id%TYPE) IS
    SELECT last_name FROM emp_pnu WHERE job_id = p_job ORDER BY last_name, employee_id;
  v_gasit BOOLEAN;
BEGIN
  FOR j IN c_job LOOP
    v_gasit := FALSE;
    FOR a IN c_ang(j.job_id) LOOP
      v_gasit := TRUE;
      INSERT INTO mesaje_pnu VALUES (j.job_id || ': ' || a.last_name);
    END LOOP;
    IF NOT v_gasit THEN
      INSERT INTO mesaje_pnu VALUES (j.job_id || ': niciun angajat');
    END IF;
  END LOOP;
END;
/
SELECT rezultate FROM mesaje_pnu ORDER BY rezultate;
-- #endregion
