-- #region solutie
SELECT COUNT(*) AS cu_not_in
FROM   dep_pnu
WHERE  department_id NOT IN (SELECT department_id FROM emp_pnu);

SELECT COUNT(*) AS cu_not_exists
FROM   dep_pnu d
WHERE  NOT EXISTS (SELECT 1 FROM emp_pnu e WHERE e.department_id = d.department_id);

-- NOT IN corectat: fără NULL în listă
SELECT COUNT(*) AS not_in_corect
FROM   dep_pnu
WHERE  department_id NOT IN (SELECT department_id FROM emp_pnu WHERE department_id IS NOT NULL);
-- #endregion
