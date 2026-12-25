-- #region solutie
CREATE TABLE emp_arhiva_pnu AS
SELECT e.*, SYSDATE AS data_stergere, USER AS sters_de FROM emp_pnu e WHERE 1 = 0;

CREATE OR REPLACE TRIGGER tr_arhiva_pnu
  AFTER DELETE ON emp_pnu
  FOR EACH ROW
DECLARE
  PRAGMA AUTONOMOUS_TRANSACTION;      -- arhiva rămâne și după ROLLBACK
BEGIN
  INSERT INTO emp_arhiva_pnu (employee_id, first_name, last_name, email, phone_number, hire_date, job_id,
                              salary, commission_pct, manager_id, department_id, data_stergere, sters_de)
  VALUES (:OLD.employee_id, :OLD.first_name, :OLD.last_name, :OLD.email, :OLD.phone_number, :OLD.hire_date, :OLD.job_id,
          :OLD.salary, :OLD.commission_pct, :OLD.manager_id, :OLD.department_id, SYSDATE, USER);
  COMMIT;
END;
/
DELETE FROM emp_pnu WHERE employee_id = 107;
ROLLBACK;
SELECT employee_id, last_name, salary FROM emp_arhiva_pnu;
SELECT COUNT(*) AS inca_angajat FROM emp_pnu WHERE employee_id = 107;
-- #endregion
