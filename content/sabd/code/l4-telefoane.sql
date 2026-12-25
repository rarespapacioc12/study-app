-- #region solutie
CREATE OR REPLACE TYPE telefoane_pnu AS VARRAY(5) OF VARCHAR2(20);
/
-- același conținut ca tablou imbricat, pentru CARDINALITY
CREATE OR REPLACE TYPE telefoane_nt_pnu AS TABLE OF VARCHAR2(20);
/
ALTER TABLE emp_pnu ADD (telefoane telefoane_pnu);
-- telefonul propriu și cel al șefului direct
UPDATE emp_pnu e
SET    e.telefoane = CAST(MULTISET(SELECT t.phone_number
                                   FROM   employees t
                                   WHERE  t.employee_id IN (e.employee_id, e.manager_id)) AS telefoane_pnu)
WHERE  e.employee_id BETWEEN 100 AND 109;
-- cel puțin două telefoane: cu TABLE
SELECT e.employee_id, e.last_name, LISTAGG(t.COLUMN_VALUE, ', ') WITHIN GROUP (ORDER BY t.COLUMN_VALUE) AS numere
FROM   emp_pnu e, TABLE(e.telefoane) t
GROUP  BY e.employee_id, e.last_name
HAVING COUNT(*) >= 2
ORDER  BY e.employee_id;
-- cu CARDINALITY, după conversia vectorului
SELECT employee_id, last_name, CARDINALITY(CAST(telefoane AS telefoane_nt_pnu)) AS nr
FROM   emp_pnu
WHERE  CARDINALITY(CAST(telefoane AS telefoane_nt_pnu)) >= 2
ORDER  BY employee_id;
-- #endregion
