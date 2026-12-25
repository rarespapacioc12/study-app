@/w/code/l1-legatura.sql
-- variabila ramane disponibila si dupa bloc, in SQL
SELECT :g_total / COUNT(*) AS raport FROM employees WHERE department_id = 90;
