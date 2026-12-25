@/w/code/l1-totiveteranii.sql
SELECT employee_id, COUNT(*) AS linii FROM job_history GROUP BY employee_id HAVING COUNT(*) = 2 ORDER BY 1;
PROMPT == a doua metoda: numarare
SELECT w.project_id FROM works_on w WHERE w.employee_id IN (SELECT employee_id FROM job_history GROUP BY employee_id HAVING COUNT(*) = 2)
GROUP BY w.project_id HAVING COUNT(DISTINCT w.employee_id) = (SELECT COUNT(COUNT(*)) FROM job_history GROUP BY employee_id HAVING COUNT(*) = 2) ORDER BY 1;
