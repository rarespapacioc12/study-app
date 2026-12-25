-- #region solutie
SELECT DECODE(GROUPING(department_id), 1, 'toate', department_id) AS departament,
       DECODE(GROUPING(job_id), 1, 'toate', job_id)               AS job,
       SUM(salary) AS total, GROUPING_ID(department_id, job_id)   AS nivel
FROM   employees
WHERE  department_id IN (20, 90, 110)
GROUP  BY GROUPING SETS ((department_id), (job_id), ())
ORDER  BY nivel, departament, job;
-- #endregion
