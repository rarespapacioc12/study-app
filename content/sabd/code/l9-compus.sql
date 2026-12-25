-- #region solutie
CREATE OR REPLACE TRIGGER check_sal_pnu
  FOR INSERT OR UPDATE OF salary, job_id ON emp_pnu
  WHEN (NEW.job_id <> 'AD_PRES')
  COMPOUND TRIGGER

  TYPE t_linie IS RECORD (
    cod emp_pnu.employee_id%TYPE,
    job emp_pnu.job_id%TYPE,
    sal emp_pnu.salary%TYPE
  );
  TYPE t_linii IS TABLE OF t_linie INDEX BY PLS_INTEGER;
  g_linii t_linii;            -- se golește singur la fiecare comandă
  v_min   emp_pnu.salary%TYPE;
  v_max   emp_pnu.salary%TYPE;

  AFTER EACH ROW IS
    v_i PLS_INTEGER := g_linii.COUNT + 1;
  BEGIN
    g_linii(v_i).cod := :NEW.employee_id;
    g_linii(v_i).job := :NEW.job_id;
    g_linii(v_i).sal := :NEW.salary;
  END AFTER EACH ROW;

  AFTER STATEMENT IS
  BEGIN
    FOR i IN 1 .. g_linii.COUNT LOOP
      SELECT MIN(salary), MAX(salary) INTO v_min, v_max
      FROM   emp_pnu
      WHERE  job_id = g_linii(i).job
      AND    employee_id <> g_linii(i).cod;
      IF g_linii(i).sal < v_min OR g_linii(i).sal > v_max THEN
        RAISE_APPLICATION_ERROR(-20330, 'angajatul ' || g_linii(i).cod || ': salariul nu este intre '
                                || v_min || ' si ' || v_max);
      END IF;
    END LOOP;
  END AFTER STATEMENT;
END check_sal_pnu;
/
-- reușește
UPDATE emp_pnu SET salary = 3500 WHERE last_name = 'Stiles';
-- eșuează
UPDATE emp_pnu SET salary = 5000 WHERE last_name = 'Stiles';
SELECT last_name, salary FROM emp_pnu WHERE last_name = 'Stiles';
ROLLBACK;
DROP TRIGGER check_sal_pnu;
-- #endregion
