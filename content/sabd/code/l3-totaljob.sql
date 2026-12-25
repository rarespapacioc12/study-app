-- #region solutie
DECLARE
  TYPE t_total IS TABLE OF NUMBER INDEX BY VARCHAR2(10);
  v_tot t_total;
  v_k   VARCHAR2(10);
BEGIN
  FOR r IN (SELECT job_id, salary FROM employees) LOOP
    IF v_tot.EXISTS(r.job_id) THEN
      v_tot(r.job_id) := v_tot(r.job_id) + r.salary;
    ELSE
      v_tot(r.job_id) := r.salary;
    END IF;
  END LOOP;
  v_k := v_tot.FIRST;
  WHILE v_k IS NOT NULL LOOP
    DBMS_OUTPUT.PUT_LINE(v_k || ' ' || v_tot(v_k));
    v_k := v_tot.NEXT(v_k);
  END LOOP;
END;
/
SELECT job_id, SUM(salary) AS total FROM employees GROUP BY job_id ORDER BY job_id;
-- #endregion
