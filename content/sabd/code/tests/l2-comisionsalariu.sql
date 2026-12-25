-- pregatim cazurile limita
UPDATE emp_pnu SET salary = 999  WHERE employee_id = 101;
UPDATE emp_pnu SET salary = 1000 WHERE employee_id = 102;
UPDATE emp_pnu SET salary = 1500 WHERE employee_id = 103;
UPDATE emp_pnu SET salary = NULL WHERE employee_id = 104;
DEFINE p_cod = 100
@/w/code/l2-comisionsalariu.sql
DEFINE p_cod = 101
@/w/code/l2-comisionsalariu.sql
DEFINE p_cod = 102
@/w/code/l2-comisionsalariu.sql
DEFINE p_cod = 103
@/w/code/l2-comisionsalariu.sql
DEFINE p_cod = 104
@/w/code/l2-comisionsalariu.sql
SELECT employee_id, commission_pct FROM emp_pnu WHERE employee_id BETWEEN 100 AND 104 ORDER BY 1;
ROLLBACK;
