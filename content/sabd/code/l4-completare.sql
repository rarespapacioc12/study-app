-- #region solutie
UPDATE dep_pnu d
SET    d.info = CAST(MULTISET(SELECT ang_job_pnu(e.employee_id, e.job_id)
                              FROM   emp_pnu e
                              WHERE  e.department_id = d.department_id) AS info_pnu);
SELECT department_id, CARDINALITY(info) AS nr_angajati
FROM   dep_pnu
ORDER  BY department_id;
-- #endregion
