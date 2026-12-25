-- #region solutie
SELECT CASE WHEN GROUPING(d.department_name) = 1 THEN 'TOTAL GENERAL'
            ELSE NVL(d.department_name, '(fara departament)') END AS departament,
       CASE WHEN GROUPING(d.department_name) = 1 THEN NULL
            WHEN GROUPING(j.job_title) = 1 THEN 'toate job-urile'
            ELSE j.job_title END AS job,
       ROUND(AVG(e.salary), 2) AS salariu_mediu
FROM   employees e
       JOIN jobs j ON j.job_id = e.job_id
       LEFT JOIN departments d ON d.department_id = e.department_id   -- îl păstrează pe angajatul fără departament
GROUP  BY ROLLUP(d.department_name, j.job_title)
ORDER  BY GROUPING(d.department_name), d.department_name, GROUPING(j.job_title), j.job_title;
-- #endregion
