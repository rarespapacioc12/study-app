-- #region solutie
-- a) SUM(CASE ...)
SELECT job_id AS "Job",
       SUM(CASE WHEN department_id = 30 THEN salary END) AS "Dep30",
       SUM(CASE WHEN department_id = 60 THEN salary END) AS "Dep60",
       SUM(CASE WHEN department_id = 90 THEN salary END) AS "Dep90",
       SUM(salary)                                       AS "Total"
FROM   employees
GROUP  BY job_id
ORDER  BY job_id;

-- b) PIVOT: totalul pe job se calculează înainte, cu o funcție analitică
SELECT job_id AS "Job", dep30 AS "Dep30", dep60 AS "Dep60", dep90 AS "Dep90", total AS "Total"
FROM  (SELECT job_id, department_id, salary,
              SUM(salary) OVER (PARTITION BY job_id) AS total
       FROM   employees)
PIVOT (SUM(salary) FOR department_id IN (30 AS dep30, 60 AS dep60, 90 AS dep90))
ORDER  BY job_id;
-- #endregion
