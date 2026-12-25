DEFINE p_sal = 3000
@/w/code/l5-comision.sql
DEFINE p_sal = 100
@/w/code/l5-comision.sql
SELECT COUNT(*) AS sub_3000, COUNT(commission_pct) AS cu_comision FROM emp_pnu WHERE salary < 3000;
