@/w/code/l1-treijoburi.sql
PROMPT == cine sunt
COLUMN joburi FORMAT A40
SELECT employee_id, COUNT(*) AS perioade, COUNT(DISTINCT job_id) AS diferite, LISTAGG(job_id, ', ') WITHIN GROUP (ORDER BY job_id) AS joburi
FROM (SELECT employee_id, job_id FROM employees UNION ALL SELECT employee_id, job_id FROM job_history)
GROUP BY employee_id HAVING COUNT(*) >= 3 ORDER BY 1;
