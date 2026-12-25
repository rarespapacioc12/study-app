-- #region solutie
-- Greșit: GOTO din handler înapoi în blocul curent (nu se compilează)
DECLARE
  v_raport NUMBER;
BEGIN
  SELECT salary / NVL(commission_pct, 0) INTO v_raport
  FROM   emp_pnu
  WHERE  hire_date = (SELECT MIN(hire_date) FROM emp_pnu);
  <<eticheta>>
  INSERT INTO mesaje_pnu VALUES ('raport: ' || v_raport);
EXCEPTION
  WHEN ZERO_DIVIDE THEN
    v_raport := NULL;
    GOTO eticheta;
END;
/
-- Corect: comanda riscantă stă într-un subbloc
DECLARE
  v_raport NUMBER;
BEGIN
  BEGIN
    SELECT salary / NVL(commission_pct, 0) INTO v_raport
    FROM   emp_pnu
    WHERE  hire_date = (SELECT MIN(hire_date) FROM emp_pnu);
  EXCEPTION
    WHEN ZERO_DIVIDE THEN
      DBMS_OUTPUT.PUT_LINE(SQLERRM);
      v_raport := NULL;
  END;
  INSERT INTO mesaje_pnu VALUES ('raport: ' || NVL(TO_CHAR(v_raport), 'fara comision'));
END;
/
-- #endregion
