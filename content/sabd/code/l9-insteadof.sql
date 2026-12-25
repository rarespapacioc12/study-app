-- #region solutie
CREATE OR REPLACE TRIGGER tr_view_emp_pnu
  INSTEAD OF INSERT OR UPDATE OR DELETE ON view_emp_pnu
  FOR EACH ROW
DECLARE
  v_nr NUMBER;
BEGIN
  IF INSERTING THEN
    SELECT COUNT(*) INTO v_nr FROM new_dep_pnu WHERE department_id = :NEW.department_id;
    IF v_nr = 0 THEN
      INSERT INTO new_dep_pnu (department_id, department_name, location_id)
      VALUES (:NEW.department_id, :NEW.department_name, :NEW.location_id);
    END IF;
    INSERT INTO new_emp_pnu (employee_id, last_name, salary, department_id, email, job_id, hire_date)
    VALUES (:NEW.employee_id, :NEW.last_name, :NEW.salary, :NEW.department_id, :NEW.email, :NEW.job_id, SYSDATE);
  ELSIF UPDATING THEN
    UPDATE new_emp_pnu
    SET    last_name = :NEW.last_name, salary = :NEW.salary, department_id = :NEW.department_id,
           email = :NEW.email, job_id = :NEW.job_id
    WHERE  employee_id = :OLD.employee_id;
    IF UPDATING('department_name') OR UPDATING('location_id') THEN
      UPDATE new_dep_pnu
      SET    department_name = :NEW.department_name, location_id = :NEW.location_id
      WHERE  department_id = :NEW.department_id;
    END IF;
  ELSE
    DELETE FROM new_emp_pnu WHERE employee_id = :OLD.employee_id;
  END IF;
END;
/
INSERT INTO view_emp_pnu
VALUES (901, 'Ionescu', 5000, 300, 'IONESCU', 'IT_PROG', 'Cercetare', 1700);
SELECT employee_id, last_name, salary, department_id FROM new_emp_pnu WHERE employee_id = 901;
SELECT department_id, department_name, location_id FROM new_dep_pnu WHERE department_id = 300;

UPDATE view_emp_pnu SET salary = 6000 WHERE employee_id = 901;
UPDATE view_emp_pnu SET department_name = 'Dezvoltare' WHERE employee_id = 901;
SELECT employee_id, last_name, salary, department_id FROM new_emp_pnu WHERE employee_id = 901;
SELECT department_id, department_name, location_id FROM new_dep_pnu WHERE department_id = 300;

DELETE FROM view_emp_pnu WHERE employee_id = 901;
SELECT COUNT(*) AS angajati_901 FROM new_emp_pnu WHERE employee_id = 901;
SELECT COUNT(*) AS departament_300 FROM new_dep_pnu WHERE department_id = 300;
ROLLBACK;
DROP TRIGGER tr_view_emp_pnu;
DROP VIEW view_emp_pnu;
DROP TABLE new_emp_pnu PURGE;
DROP TABLE new_dep_pnu PURGE;
-- #endregion
