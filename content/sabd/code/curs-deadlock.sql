-- Curs 7, slide 16: tranzactia autonoma nu vede modificarile celei principale si se poate bloca cu ea
-- #region solutie
CREATE OR REPLACE FUNCTION salariu_vazut_pnu RETURN NUMBER IS
  PRAGMA AUTONOMOUS_TRANSACTION;
  v_sal emp_pnu.salary%TYPE;
BEGIN
  SELECT salary INTO v_sal FROM emp_pnu WHERE employee_id = 100;
  RETURN v_sal;                                        -- fara LMD: COMMIT nu este obligatoriu
END;
/
CREATE OR REPLACE PROCEDURE modifica_autonom_pnu IS
  PRAGMA AUTONOMOUS_TRANSACTION;
BEGIN
  UPDATE emp_pnu SET salary = 1 WHERE employee_id = 100;
  COMMIT;
END;
/
CREATE OR REPLACE PROCEDURE fara_commit_pnu IS
  PRAGMA AUTONOMOUS_TRANSACTION;
BEGIN
  INSERT INTO mesaje_pnu VALUES ('nu se pastreaza');
END;
/
BEGIN
  UPDATE emp_pnu SET salary = 30000 WHERE employee_id = 100;
  DBMS_OUTPUT.PUT_LINE('Vazut din tranzactia autonoma: ' || salariu_vazut_pnu);
  BEGIN
    modifica_autonom_pnu;                              -- asteapta blocarea tinuta chiar de apelant
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Aceeasi linie: ORA' || SQLCODE);
  END;
  BEGIN
    fara_commit_pnu;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Fara COMMIT: ORA' || SQLCODE);
  END;
  ROLLBACK;
END;
/
-- #endregion
SELECT salary, (SELECT COUNT(*) FROM mesaje_pnu) AS mesaje FROM emp_pnu WHERE employee_id = 100;
