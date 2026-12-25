-- Lab 7, tema 1: marire pentru angajatii fara comision, sub media departamentului
-- #region solutie
CREATE OR REPLACE PROCEDURE mareste_sub_medie_pnu (p_valoare IN NUMBER) IS
BEGIN
  UPDATE emp_pnu e
  SET    salary = salary + p_valoare
  WHERE  commission_pct IS NULL
  AND    salary < (SELECT AVG(salary) FROM emp_pnu WHERE department_id = e.department_id);
  DBMS_OUTPUT.PUT_LINE('Angajati afectati: ' || SQL%ROWCOUNT);
END mareste_sub_medie_pnu;
/
EXECUTE mareste_sub_medie_pnu(100)
-- #endregion
SELECT COUNT(*) AS modificati, MIN(e.salary - h.salary) AS dif_min, MAX(e.salary - h.salary) AS dif_max
FROM emp_pnu e JOIN employees h ON h.employee_id = e.employee_id WHERE e.salary <> h.salary;
WITH m AS (SELECT department_id, AVG(salary) medie FROM employees GROUP BY department_id)
SELECT COUNT(*) AS asteptati FROM employees e JOIN m ON m.department_id = e.department_id WHERE e.commission_pct IS NULL AND e.salary < m.medie;
ROLLBACK;
