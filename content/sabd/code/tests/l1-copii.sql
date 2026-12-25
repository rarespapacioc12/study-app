COLUMN search_condition_vc FORMAT A30
PROMPT == doar CREATE TABLE ... AS SELECT, inainte de ALTER TABLE
CREATE TABLE proba AS SELECT * FROM employees;
SELECT COUNT(*) AS linii FROM proba;
SELECT constraint_type AS tip, search_condition_vc FROM user_constraints WHERE table_name = 'PROBA' ORDER BY 2;
SELECT COUNT(*) AS indecsi FROM user_indexes WHERE table_name = 'PROBA';
DROP TABLE proba PURGE;
PROMPT == scriptul, rulat de doua ori (idempotent)
@/w/code/l1-copii.sql
@/w/code/l1-copii.sql
SELECT 'emp_pnu' AS copia, COUNT(*) AS linii FROM emp_pnu UNION ALL
SELECT 'dep_pnu', COUNT(*) FROM dep_pnu UNION ALL
SELECT 'jobs_pnu', COUNT(*) FROM jobs_pnu;
SELECT constraint_type AS tip, COUNT(*) AS nr FROM user_constraints
WHERE table_name IN ('EMP_PNU','DEP_PNU','JOBS_PNU') GROUP BY constraint_type ORDER BY 1;
