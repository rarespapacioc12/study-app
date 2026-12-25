-- #region solutie
-- operatorii MULTISET cer un tablou imbricat; sys.odcivarchar2list este vector
CREATE OR REPLACE TYPE joburi_pnu AS TABLE OF VARCHAR2(10);
/
SELECT COLUMN_VALUE AS job_id
FROM   TABLE(CAST(MULTISET(SELECT DISTINCT job_id FROM employees WHERE department_id = 50) AS joburi_pnu)
             MULTISET EXCEPT
             CAST(MULTISET(SELECT DISTINCT job_id FROM employees WHERE department_id = 80) AS joburi_pnu))
ORDER  BY 1;
-- verificare
SELECT job_id FROM employees WHERE department_id = 50
MINUS
SELECT job_id FROM employees WHERE department_id = 80
ORDER  BY job_id;
-- #endregion
