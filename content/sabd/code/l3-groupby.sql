-- #region solutie
-- ce ar scrie SQL-ul in locul sarcinilor 2.4 si 2.5
SELECT job_id, SUM(salary) AS total
FROM   employees GROUP BY job_id ORDER BY job_id;
SELECT department_id, ROUND(AVG(salary), 2) AS media
FROM   employees
WHERE  department_id IS NOT NULL
GROUP  BY department_id ORDER BY department_id;
-- unde ajuta colectia: aceleasi totaluri, folosite de mai multe ori fara alt acces la tabel
DECLARE
  TYPE t_total IS TABLE OF NUMBER INDEX BY VARCHAR2(10);
  v_tot t_total;
BEGIN
  FOR r IN (SELECT job_id, SUM(salary) AS total FROM employees GROUP BY job_id) LOOP
    v_tot(r.job_id) := r.total;
  END LOOP;
  FOR r IN (SELECT last_name, job_id, salary FROM employees WHERE department_id = 60
            ORDER BY employee_id) LOOP
    DBMS_OUTPUT.PUT_LINE(r.last_name || ': ' || ROUND(100 * r.salary / v_tot(r.job_id), 1)
                         || '% din totalul ' || r.job_id);
  END LOOP;
END;
/
-- #endregion
