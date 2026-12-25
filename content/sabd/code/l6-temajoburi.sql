-- Lab 6, tema 2: joburile distincte din fiecare departament cu angajati
-- #region solutie
DECLARE
  CURSOR c_dep IS
    SELECT d.department_name,
           CURSOR(SELECT DISTINCT e.job_id FROM employees e
                  WHERE e.department_id = d.department_id ORDER BY e.job_id)
    FROM   departments d
    WHERE  EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.department_id)
    ORDER  BY d.department_id;
  v_dep   departments.department_name%TYPE;
  v_jobs  SYS_REFCURSOR;
  v_job   employees.job_id%TYPE;
  v_lista VARCHAR2(500);
BEGIN
  OPEN c_dep;
  LOOP
    FETCH c_dep INTO v_dep, v_jobs;
    EXIT WHEN c_dep%NOTFOUND;
    v_lista := NULL;
    LOOP
      FETCH v_jobs INTO v_job;
      EXIT WHEN v_jobs%NOTFOUND;
      v_lista := v_lista || CASE WHEN v_lista IS NOT NULL THEN ', ' END || v_job;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(v_dep || ': ' || v_lista);
  END LOOP;
  CLOSE c_dep;
END;
/
-- Verificare (LISTAGG cu DISTINCT exista din 19c)
SELECT d.department_name || ': ' || LISTAGG(DISTINCT e.job_id, ', ') WITHIN GROUP (ORDER BY e.job_id) AS verificare
FROM   departments d JOIN employees e ON e.department_id = d.department_id
GROUP  BY d.department_id, d.department_name
ORDER  BY d.department_id;
-- #endregion
