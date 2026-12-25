-- #region solutie
CREATE OR REPLACE PACKAGE max_ang_pkg_pnu AS
  TYPE t_dep IS TABLE OF dep_pnu.department_id%TYPE INDEX BY PLS_INTEGER;
  g_dep t_dep;
  g_n   PLS_INTEGER := 0;
END;
/
CREATE OR REPLACE TRIGGER tr_max1_pnu
  AFTER INSERT OR UPDATE OF department_id ON emp_pnu
  FOR EACH ROW
BEGIN                                     -- memorează
  max_ang_pkg_pnu.g_n := max_ang_pkg_pnu.g_n + 1;
  max_ang_pkg_pnu.g_dep(max_ang_pkg_pnu.g_n) := :NEW.department_id;
END;
/
CREATE OR REPLACE TRIGGER tr_max2_pnu
  AFTER INSERT OR UPDATE OF department_id ON emp_pnu
DECLARE                                   -- verifică
  v_nr NUMBER;
  v_n  PLS_INTEGER := max_ang_pkg_pnu.g_n;
BEGIN
  max_ang_pkg_pnu.g_n := 0;               -- resetăm înainte de o posibilă eroare
  FOR i IN 1 .. v_n LOOP
    SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE department_id = max_ang_pkg_pnu.g_dep(i);
    IF v_nr > 50 THEN
      RAISE_APPLICATION_ERROR(-20850, 'maximum 50 de angajati in ' || max_ang_pkg_pnu.g_dep(i));
    END IF;
  END LOOP;
END;
/
-- 45 + 5
UPDATE emp_pnu SET department_id = 50 WHERE department_id = 60;
ROLLBACK;
-- 45 + 8
UPDATE emp_pnu SET department_id = 50 WHERE department_id IN (60, 90);
-- #endregion
