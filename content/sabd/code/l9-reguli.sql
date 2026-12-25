-- #region solutie
-- 1. salariul este pozitiv și cel mult 50000: CHECK
ALTER TABLE emp_pnu ADD CONSTRAINT ck_sal_max_pnu CHECK (salary <= 50000);
-- 2. numele departamentului este unic: UNIQUE
ALTER TABLE dep_pnu ADD CONSTRAINT uk_dep_nume_pnu UNIQUE (department_name);
-- 3. la ștergerea unui angajat, istoricul lui dispare: FK cu ON DELETE CASCADE
ALTER TABLE istoric_pnu DROP CONSTRAINT fk_istoric_emp_pnu;
ALTER TABLE istoric_pnu ADD CONSTRAINT fk_istoric_emp_pnu FOREIGN KEY (employee_id)
  REFERENCES emp_pnu (employee_id) ON DELETE CASCADE;
-- 4. salariul nu scade: trigger, pentru că se compară valoarea veche cu cea nouă
CREATE OR REPLACE TRIGGER tr_sal_nescazut_pnu
  BEFORE UPDATE OF salary ON emp_pnu FOR EACH ROW
  WHEN (NEW.salary < OLD.salary)
BEGIN
  RAISE_APPLICATION_ERROR(-20222, 'salariul nu poate fi micsorat');
END;
/
-- 5. cel mult 50 de angajați pe departament: trigger compus (sarcina 5.3), pentru că se numără mai multe linii
UPDATE emp_pnu SET salary = 60000 WHERE employee_id = 100;
UPDATE dep_pnu SET department_name = 'Sales' WHERE department_id = 10;
UPDATE emp_pnu SET salary = 1 WHERE employee_id = 100;
-- #endregion
