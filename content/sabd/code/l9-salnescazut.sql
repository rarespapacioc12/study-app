-- #region solutie
-- (a) condiția în clauza WHEN
CREATE OR REPLACE TRIGGER tr_sal_a_pnu
  BEFORE UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.salary < OLD.salary)
BEGIN
  RAISE_APPLICATION_ERROR(-20222, 'varianta a: salariul nu poate fi micsorat');
END;
/
UPDATE emp_pnu SET salary = salary - 1 WHERE employee_id = 100;
UPDATE emp_pnu SET salary = salary + 1 WHERE employee_id = 100;
ROLLBACK;
DROP TRIGGER tr_sal_a_pnu;
-- (b) condiția într-un IF
CREATE OR REPLACE TRIGGER tr_sal_b_pnu
  BEFORE UPDATE OF salary ON emp_pnu
  FOR EACH ROW
BEGIN
  IF :NEW.salary < :OLD.salary THEN
    RAISE_APPLICATION_ERROR(-20222, 'varianta b: salariul nu poate fi micsorat');
  END IF;
END;
/
UPDATE emp_pnu SET salary = salary - 1 WHERE employee_id = 100;
UPDATE emp_pnu SET salary = salary + 1 WHERE employee_id = 100;
ROLLBACK;
DROP TRIGGER tr_sal_b_pnu;
-- (c) WHEN și apel de procedură
CREATE OR REPLACE PROCEDURE verifica_sal_pnu (p_vechi NUMBER, p_nou NUMBER) IS
BEGIN
  RAISE_APPLICATION_ERROR(-20222, 'varianta c: salariul nu poate scadea de la ' || p_vechi || ' la ' || p_nou);
END;
/
CREATE OR REPLACE TRIGGER tr_sal_c_pnu
  BEFORE UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.salary < OLD.salary)
CALL verifica_sal_pnu(:OLD.salary, :NEW.salary)
/
UPDATE emp_pnu SET salary = salary - 1 WHERE employee_id = 100;
UPDATE emp_pnu SET salary = salary + 1 WHERE employee_id = 100;
ROLLBACK;
DROP TRIGGER tr_sal_c_pnu;
DROP PROCEDURE verifica_sal_pnu;
-- #endregion
