-- #region solutie
CREATE OR REPLACE TRIGGER tr_audit_sal_pnu
  AFTER UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  -- <> cu NULL dă NULL, deci cazurile NULL se scriu separat
  WHEN (NEW.salary <> OLD.salary
        OR (NEW.salary IS NULL AND OLD.salary IS NOT NULL)
        OR (NEW.salary IS NOT NULL AND OLD.salary IS NULL))
BEGIN
  INSERT INTO audit_sal_pnu (utilizator, data_ora, cod_ang, sal_vechi, sal_nou)
  VALUES (USER, SYSDATE, :OLD.employee_id, :OLD.salary, :NEW.salary);
END;
/
UPDATE emp_pnu SET salary = salary * 1.1 WHERE department_id = 90;
SELECT cod_ang, sal_vechi, sal_nou FROM audit_sal_pnu ORDER BY cod_ang;
ROLLBACK;
SELECT COUNT(*) AS dupa_rollback FROM audit_sal_pnu;
-- Varianta care păstrează jurnalul: tranzacție autonomă
CREATE OR REPLACE TRIGGER tr_audit_sal_pnu
  AFTER UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.salary <> OLD.salary)
DECLARE
  PRAGMA AUTONOMOUS_TRANSACTION;
BEGIN
  INSERT INTO audit_sal_pnu (utilizator, data_ora, cod_ang, sal_vechi, sal_nou)
  VALUES (USER, SYSDATE, :OLD.employee_id, :OLD.salary, :NEW.salary);
  COMMIT;
END;
/
UPDATE emp_pnu SET salary = salary * 1.1 WHERE department_id = 90;
ROLLBACK;
SELECT COUNT(*) AS autonom_dupa_rollback FROM audit_sal_pnu;
DROP TRIGGER tr_audit_sal_pnu;
-- #endregion
