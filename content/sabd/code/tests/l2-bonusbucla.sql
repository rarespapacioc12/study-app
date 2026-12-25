DEFINE p_dep = 90
@/w/code/l2-bonusbucla.sql
SELECT cod_ang, valoare FROM bonus_pnu ORDER BY cod_ang;
DEFINE p_dep = 50
@/w/code/l2-bonusbucla.sql
DEFINE p_dep = 120
@/w/code/l2-bonusbucla.sql
PROMPT diferente fata de varianta cu un singur INSERT, departamentul 50:
SELECT COUNT(*) AS diferente
FROM   bonus_pnu b JOIN emp_pnu e ON e.employee_id = b.cod_ang
WHERE  e.department_id = 50
AND    b.valoare <> e.salary * CASE WHEN e.salary >= (SELECT AVG(salary) FROM emp_pnu WHERE department_id = 50) THEN 0.10 ELSE 0.05 END;
ROLLBACK;
