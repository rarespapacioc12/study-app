COLUMN numere FORMAT A40
@/w/code/l4-telefoane.sql
SELECT COUNT(CASE WHEN telefoane IS NOT NULL THEN 1 END) AS angajati_cu_colectie FROM emp_pnu;
SELECT e.last_name, t.COLUMN_VALUE AS telefon FROM emp_pnu e, TABLE(e.telefoane) t WHERE e.employee_id = 100;
