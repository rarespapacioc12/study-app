-- #region solutie
-- Greșit: trigger de linie care numără în emp_pnu
CREATE OR REPLACE TRIGGER tr_max_ang_pnu
  BEFORE INSERT OR UPDATE OF department_id ON emp_pnu
  FOR EACH ROW
DECLARE
  v_nr NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE department_id = :NEW.department_id;
  IF v_nr >= 50 THEN
    RAISE_APPLICATION_ERROR(-20850, 'maximum 50 de angajati');
  END IF;
END;
/
-- o linie cu VALUES: merge
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
VALUES (900, 'T', 'T900', SYSDATE, 'ST_CLERK', 50);
-- INSERT ... SELECT: ORA-04091
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
SELECT 900 + LEVEL, 'T', 'T' || (900 + LEVEL), SYSDATE, 'ST_CLERK', 50
FROM   dual CONNECT BY LEVEL <= 3;
-- ORA-04091
UPDATE emp_pnu SET department_id = 50 WHERE department_id = 60;
ROLLBACK;
DROP TRIGGER tr_max_ang_pnu;

-- Corect: trigger compus
CREATE OR REPLACE TRIGGER tr_max_ang_pnu
  FOR INSERT OR UPDATE OF department_id ON emp_pnu
  COMPOUND TRIGGER

  TYPE t_dep IS TABLE OF BOOLEAN INDEX BY PLS_INTEGER;
  g_dep t_dep;               -- indicele este codul departamentului, deci fără dubluri

  AFTER EACH ROW IS
  BEGIN
    IF :NEW.department_id IS NOT NULL THEN
      g_dep(:NEW.department_id) := TRUE;
    END IF;
  END AFTER EACH ROW;

  AFTER STATEMENT IS
    v_dep PLS_INTEGER := g_dep.FIRST;
    v_nr  NUMBER;
  BEGIN
    WHILE v_dep IS NOT NULL LOOP
      SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE department_id = v_dep;
      IF v_nr > 50 THEN
        RAISE_APPLICATION_ERROR(-20850, 'departamentul ' || v_dep || ' ar avea ' || v_nr
                                || ' de angajati; maximum 50');
      END IF;
      v_dep := g_dep.NEXT(v_dep);
    END LOOP;
  END AFTER STATEMENT;
END tr_max_ang_pnu;
/
-- #endregion
