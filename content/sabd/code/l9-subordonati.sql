-- #region solutie
CREATE OR REPLACE TRIGGER tr_max_sub_pnu
  FOR INSERT OR UPDATE OF manager_id ON emp_pnu
  COMPOUND TRIGGER

  c_max CONSTANT PLS_INTEGER := 10;
  TYPE t_mgr IS TABLE OF BOOLEAN INDEX BY PLS_INTEGER;
  g_mgr t_mgr;                         -- managerii care primesc subordonați

  AFTER EACH ROW IS
  BEGIN
    IF :NEW.manager_id IS NOT NULL THEN
      g_mgr(:NEW.manager_id) := TRUE;
    END IF;
  END AFTER EACH ROW;

  AFTER STATEMENT IS
    v_mgr PLS_INTEGER := g_mgr.FIRST;
    v_nr  NUMBER;
  BEGIN
    WHILE v_mgr IS NOT NULL LOOP
      SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE manager_id = v_mgr;
      IF v_nr > c_max THEN
        RAISE_APPLICATION_ERROR(-20860, 'managerul ' || v_mgr || ' ar avea ' || v_nr || ' subordonati');
      END IF;
      v_mgr := g_mgr.NEXT(v_mgr);
    END LOOP;
  END AFTER STATEMENT;
END tr_max_sub_pnu;
/
-- 145 are 6 subordonați; mutăm la el 4, apoi 6
UPDATE emp_pnu SET manager_id = 145 WHERE employee_id IN (156, 157, 158, 159);
SELECT COUNT(*) AS subordonati_145 FROM emp_pnu WHERE manager_id = 145;
ROLLBACK;
UPDATE emp_pnu SET manager_id = 145 WHERE manager_id = 146;
SELECT COUNT(*) AS subordonati_145 FROM emp_pnu WHERE manager_id = 145;
-- #endregion
