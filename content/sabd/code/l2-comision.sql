-- #region solutie
BEGIN
  UPDATE emp_pnu
  SET    commission_pct = &p_com / 100
  WHERE  department_id = &p_cod_dep
  AND    commission_pct IS NULL;
  IF SQL%ROWCOUNT = 0 THEN
    DBMS_OUTPUT.PUT_LINE('Nicio linie actualizata');
  ELSE
    DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linii actualizate');
  END IF;
END;
/
ROLLBACK;
-- #endregion
