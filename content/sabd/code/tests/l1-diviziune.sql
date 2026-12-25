@/w/code/l1-diviziune.sql
PROMPT == multime vida (buget 99): metoda 1 ii da pe toti, metoda 2 pe nimeni
SELECT COUNT(*) AS metoda1 FROM employees e WHERE NOT EXISTS (SELECT 1 FROM projects p WHERE p.budget = 99
 AND NOT EXISTS (SELECT 1 FROM works_on w WHERE w.project_id = p.project_id AND w.employee_id = e.employee_id));
SELECT COUNT(*) AS metoda2 FROM (SELECT w.employee_id FROM works_on w JOIN projects p ON p.project_id = w.project_id WHERE p.budget = 99
 GROUP BY w.employee_id HAVING COUNT(DISTINCT w.project_id) = (SELECT COUNT(*) FROM projects WHERE budget = 99));
