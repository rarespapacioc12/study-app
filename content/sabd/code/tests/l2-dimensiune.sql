DEFINE p_cod = 50
@/w/code/l2-dimensiune.sql
DEFINE p_cod = 80
@/w/code/l2-dimensiune.sql
DEFINE p_cod = 30
@/w/code/l2-dimensiune.sql
DEFINE p_cod = 120
@/w/code/l2-dimensiune.sql
DEFINE p_cod = 999
@/w/code/l2-dimensiune.sql
PROMPT toate departamentele:
SELECT dimensiune, COUNT(*) AS departamente
FROM  (SELECT CASE WHEN COUNT(e.employee_id) > 30 THEN 'mare' WHEN COUNT(e.employee_id) >= 10 THEN 'mediu' ELSE 'mic' END AS dimensiune
       FROM departments d LEFT JOIN employees e ON e.department_id = d.department_id GROUP BY d.department_id)
GROUP BY dimensiune ORDER BY dimensiune;
