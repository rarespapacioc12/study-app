@/w/code/l4-obiecte.sql
UPDATE dep_pnu d SET d.info = CAST(MULTISET(SELECT ang_job_pnu(e.employee_id, e.job_id) FROM emp_pnu e WHERE e.department_id = d.department_id) AS info_pnu);
@/w/code/l4-colectie90.sql
SELECT COUNT(CASE WHEN info IS NOT NULL THEN 1 END) AS nenule_dupa_rollback FROM dep_pnu;
