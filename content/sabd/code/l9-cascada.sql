-- #region solutie
INSERT INTO dep_pnu (department_id, department_name) VALUES (310, 'Test');
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
VALUES (901, 'A', 'A901', SYSDATE, 'IT_PROG', 310);
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
VALUES (902, 'B', 'B902', SYSDATE, 'IT_PROG', 310);
COMMIT;
-- fără trigger: ORA-02292, există copii
UPDATE dep_pnu SET department_id = 311 WHERE department_id = 310;

CREATE OR REPLACE TRIGGER tr_cascada_pnu
  BEFORE DELETE OR UPDATE OF department_id ON dep_pnu
  FOR EACH ROW
BEGIN
  IF DELETING THEN
    DELETE FROM emp_pnu WHERE department_id = :OLD.department_id;
  ELSE
    UPDATE emp_pnu SET department_id = :NEW.department_id WHERE department_id = :OLD.department_id;
  END IF;
END;
/
DELETE FROM dep_pnu WHERE department_id = 310;
SELECT COUNT(*) AS angajati_test FROM emp_pnu WHERE employee_id IN (901, 902);
-- readuce departamentul 310 și angajații lui
ROLLBACK;
-- schimbarea codului, cu trigger: copiii și părintele se schimbă în aceeași comandă
UPDATE dep_pnu SET department_id = 311 WHERE department_id = 310;
SELECT employee_id, department_id FROM emp_pnu WHERE employee_id IN (901, 902) ORDER BY 1;
ROLLBACK;

-- (*) cheia externă verificată abia la COMMIT
ALTER TABLE emp_pnu DROP CONSTRAINT fk_emp_dep_pnu;
ALTER TABLE emp_pnu ADD CONSTRAINT fk_emp_dep_pnu FOREIGN KEY (department_id)
  REFERENCES dep_pnu (department_id) DEFERRABLE INITIALLY DEFERRED;
UPDATE dep_pnu SET department_id = 311 WHERE department_id = 310;
COMMIT;
SELECT employee_id, department_id FROM emp_pnu WHERE employee_id IN (901, 902) ORDER BY 1;
-- amânarea ajută și fără trigger: părintele și copiii, în două comenzi
DROP TRIGGER tr_cascada_pnu;
UPDATE dep_pnu SET department_id = 312 WHERE department_id = 311;
UPDATE emp_pnu SET department_id = 312 WHERE department_id = 311;
COMMIT;

-- curățenie
DELETE FROM emp_pnu WHERE employee_id IN (901, 902);
DELETE FROM dep_pnu WHERE department_id = 312;
COMMIT;
ALTER TABLE emp_pnu DROP CONSTRAINT fk_emp_dep_pnu;
ALTER TABLE emp_pnu ADD CONSTRAINT fk_emp_dep_pnu FOREIGN KEY (department_id)
  REFERENCES dep_pnu (department_id);
-- #endregion
