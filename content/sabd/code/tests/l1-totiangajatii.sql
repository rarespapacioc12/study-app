@/w/code/l1-totiangajatii.sql
SELECT COUNT(*) AS linii, COUNT(w.project_id) AS cu_proiect, COUNT(DISTINCT e.employee_id) AS angajati
FROM employees e LEFT JOIN works_on w ON w.employee_id = e.employee_id;
