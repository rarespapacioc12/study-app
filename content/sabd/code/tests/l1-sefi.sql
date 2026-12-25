@/w/code/l1-sefi.sql
SELECT COUNT(*) AS linii, COUNT(commission_pct) AS cu_comision, SUM(commission_pct) AS suma FROM employees;
PROMPT == alta metoda pentru sefi
SELECT COUNT(*) AS nr_sefi FROM employees m WHERE EXISTS (SELECT 1 FROM employees e WHERE e.manager_id = m.employee_id);
