-- #region solutie
-- 3.1: tabelele cu virgulă, condițiile de join în WHERE
SELECT e.employee_id, e.last_name, COUNT(*) AS proiecte_nelivrate
FROM   employees e, works_on w, projects p
WHERE  w.employee_id = e.employee_id
AND    p.project_id  = w.project_id
AND    p.delivery_date > p.deadline
GROUP  BY e.employee_id, e.last_name
HAVING COUNT(*) >= 2
ORDER  BY e.employee_id;

-- 3.2: (+) stă lângă coloana tabelului care poate lipsi
SELECT e.employee_id, w.project_id
FROM   employees e, works_on w
WHERE  w.employee_id (+) = e.employee_id
ORDER  BY e.employee_id, w.project_id;

-- 3.3 a: join vechi în subcerere
SELECT e.employee_id, e.last_name, e.department_id
FROM   employees e
WHERE  EXISTS (SELECT 1 FROM projects p, employees m
               WHERE  m.employee_id = p.project_manager
               AND    m.department_id = e.department_id)
ORDER  BY e.employee_id;

-- 3.3 b: anti-join cu (+): păstrăm liniile fără pereche
SELECT e.employee_id, e.last_name, e.department_id
FROM   employees e,
       (SELECT DISTINCT m.department_id FROM projects p, employees m
        WHERE  m.employee_id = p.project_manager) x
WHERE  x.department_id (+) = e.department_id
AND    x.department_id IS NULL
ORDER  BY e.employee_id;

-- comparația planurilor, aici pentru 3.2
EXPLAIN PLAN SET STATEMENT_ID = 'ansi' FOR
SELECT e.employee_id, w.project_id FROM employees e LEFT JOIN works_on w ON w.employee_id = e.employee_id;
EXPLAIN PLAN SET STATEMENT_ID = 'vechi' FOR
SELECT e.employee_id, w.project_id FROM employees e, works_on w WHERE w.employee_id (+) = e.employee_id;
SELECT CASE WHEN COUNT(*) = 0 THEN 'da' ELSE 'nu' END AS acelasi_plan
FROM  (SELECT a.id, a.operation, a.options, a.object_name FROM plan_table a WHERE statement_id = 'ansi'
       MINUS
       SELECT b.id, b.operation, b.options, b.object_name FROM plan_table b WHERE statement_id = 'vechi');
-- #endregion
