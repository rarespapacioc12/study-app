-- #region solutie
ALTER TABLE dep_pnu ADD (total_sal NUMBER(12,2));
UPDATE dep_pnu d
SET    total_sal = (SELECT NVL(SUM(e.salary), 0) FROM emp_pnu e WHERE e.department_id = d.department_id);
COMMIT;
CREATE OR REPLACE PROCEDURE ajusteaza_total_pnu (
  p_dep   IN dep_pnu.department_id%TYPE,
  p_delta IN NUMBER
) IS
BEGIN
  UPDATE dep_pnu
  SET    total_sal = NVL(total_sal, 0) + NVL(p_delta, 0)
  WHERE  department_id = p_dep;      -- p_dep NULL: nicio linie
END;
/
CREATE OR REPLACE TRIGGER tr_total_pnu
  AFTER INSERT OR DELETE OR UPDATE OF salary, department_id ON emp_pnu
  FOR EACH ROW
BEGIN
  IF INSERTING THEN
    ajusteaza_total_pnu(:NEW.department_id, :NEW.salary);
  ELSIF DELETING THEN
    ajusteaza_total_pnu(:OLD.department_id, -:OLD.salary);
  ELSE
    ajusteaza_total_pnu(:OLD.department_id, -:OLD.salary);
    ajusteaza_total_pnu(:NEW.department_id, :NEW.salary);
  END IF;
END;
/
UPDATE emp_pnu SET salary = salary + 1000 WHERE employee_id = 100;
UPDATE emp_pnu SET department_id = 90 WHERE employee_id = 141;
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary, department_id)
VALUES (901, 'Nou', 'NOU901', SYSDATE, 'IT_PROG', 5000, 60);
DELETE FROM emp_pnu WHERE employee_id = 107;
SELECT department_id, total_sal FROM dep_pnu WHERE department_id IN (50, 60, 90) ORDER BY 1;
-- consistența: nicio linie înseamnă corect
SELECT d.department_id, d.total_sal, NVL(SUM(e.salary), 0) AS real
FROM   dep_pnu d LEFT JOIN emp_pnu e ON e.department_id = d.department_id
GROUP BY d.department_id, d.total_sal
HAVING d.total_sal <> NVL(SUM(e.salary), 0);
ROLLBACK;
DROP TRIGGER tr_total_pnu;
DROP PROCEDURE ajusteaza_total_pnu;
ALTER TABLE dep_pnu DROP COLUMN total_sal;
-- #endregion
