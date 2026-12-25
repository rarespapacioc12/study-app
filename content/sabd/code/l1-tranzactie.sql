-- Sarcinile 4.3-4.8: o singură tranzacție, rulată împreună
-- #region inserare
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary)
VALUES (300, 'Ionescu', 'IIONESCU', SYSDATE, 'IT_PROG', 5000);
-- #endregion
SELECT employee_id, last_name, job_id, salary, department_id FROM emp_pnu WHERE employee_id = 300;
-- #region puncta
SAVEPOINT a;
-- #endregion
-- #region stergemin
VARIABLE x NUMBER
DELETE FROM emp_pnu
WHERE  employee_id = (SELECT MIN(employee_id)      -- un singur cod, chiar dacă minimul se repetă
                      FROM   emp_pnu
                      WHERE  salary = (SELECT MIN(salary) FROM emp_pnu))
RETURNING salary INTO :x;
PRINT x
-- #endregion
SELECT COUNT(*) AS linii FROM emp_pnu;
-- #region punctb
SAVEPOINT b;
-- #endregion
-- #region stergemedie
VARIABLE y NUMBER
DELETE FROM emp_pnu
WHERE  employee_id = (
  SELECT e.employee_id
  FROM   emp_pnu e
  WHERE  NOT EXISTS (SELECT 1 FROM emp_pnu s      WHERE s.manager_id      = e.employee_id)  -- șef
  AND    NOT EXISTS (SELECT 1 FROM dep_pnu d      WHERE d.manager_id      = e.employee_id)  -- șef de departament
  AND    NOT EXISTS (SELECT 1 FROM proiecte_pnu p WHERE p.project_manager = e.employee_id)  -- manager de proiect
  AND    NOT EXISTS (SELECT 1 FROM istoric_pnu i  WHERE i.employee_id     = e.employee_id)
  AND    NOT EXISTS (SELECT 1 FROM lucreaza_pnu w WHERE w.employee_id     = e.employee_id)
  AND    NOT EXISTS (SELECT 1 FROM bonus_pnu b    WHERE b.cod_ang         = e.employee_id)
  ORDER  BY ABS(e.salary - (SELECT AVG(salary) FROM emp_pnu)), e.employee_id
  FETCH  FIRST 1 ROW ONLY)
RETURNING employee_id INTO :y;
PRINT y
-- #endregion
SELECT COUNT(*) AS linii FROM emp_pnu;
-- #region revenire
ROLLBACK TO a;
SELECT COUNT(*) AS linii,
       COUNT(CASE WHEN employee_id = 300 THEN 1 END) AS angajat_300
FROM   emp_pnu;

-- ORA-01086: b a fost definit după a, deci a dispărut
ROLLBACK TO b;

-- toată tranzacția, inclusiv inserarea
ROLLBACK;
SELECT COUNT(*) AS linii,
       COUNT(CASE WHEN employee_id = 300 THEN 1 END) AS angajat_300
FROM   emp_pnu;
-- #endregion
