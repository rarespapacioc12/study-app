-- #region solutie
-- job-uri diferite: UNION elimină dublurile
SELECT COUNT(*) AS nr_angajati
FROM  (SELECT employee_id
       FROM  (SELECT employee_id, job_id FROM employees
              UNION
              SELECT employee_id, job_id FROM job_history)
       GROUP  BY employee_id
       HAVING COUNT(*) >= 3);

-- dacă numărăm perioadele, un job deținut de două ori contează de două ori: UNION ALL
SELECT COUNT(*) AS nr_angajati_perioade
FROM  (SELECT employee_id
       FROM  (SELECT employee_id, job_id FROM employees
              UNION ALL
              SELECT employee_id, job_id FROM job_history)
       GROUP  BY employee_id
       HAVING COUNT(*) >= 3);
-- #endregion
