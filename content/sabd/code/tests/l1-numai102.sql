@/w/code/l1-numai102.sql
PROMPT == GRESIT: conditia in WHERE spune "cel putin unul", nu "numai"
SELECT DISTINCT w.employee_id FROM works_on w JOIN projects p ON p.project_id = w.project_id WHERE p.project_manager = 102 ORDER BY 1;
PROMPT == fara EXISTS intra si cei fara proiecte
SELECT COUNT(*) AS linii FROM employees e WHERE NOT EXISTS (SELECT 1 FROM works_on w JOIN projects p ON p.project_id = w.project_id WHERE w.employee_id = e.employee_id AND p.project_manager <> 102);
