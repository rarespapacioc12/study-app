-- #region solutie
-- a) FETCH FIRST
SELECT last_name, salary
FROM   employees
ORDER  BY salary DESC, employee_id
FETCH  FIRST 5 ROWS ONLY;

-- b) ROWNUM: sortarea în subcerere, tăierea în afară
SELECT last_name, salary
FROM   (SELECT last_name, salary FROM employees ORDER BY salary DESC, employee_id)
WHERE  ROWNUM <= 5;

-- c) WITH TIES: păstrează și egalii ultimului; ORDER BY doar după salariu
SELECT last_name, salary
FROM   employees
ORDER  BY salary DESC
FETCH  FIRST 5 ROWS WITH TIES;
-- #endregion
