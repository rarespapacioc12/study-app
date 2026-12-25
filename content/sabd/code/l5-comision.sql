-- #region solutie
BEGIN
  DBMS_OUTPUT.PUT_LINE('ROWCOUNT inainte de prima comanda: ' || NVL(TO_CHAR(SQL%ROWCOUNT), 'NULL'));
  UPDATE emp_pnu
  SET    commission_pct = commission_pct * 1.1
  WHERE  salary < &p_sal;
  IF SQL%FOUND THEN
    DBMS_OUTPUT.PUT_LINE('Linii actualizate: ' || SQL%ROWCOUNT);
  ELSE
    DBMS_OUTPUT.PUT_LINE('Nicio linie actualizata');
  END IF;
END;
/
ROLLBACK;
-- #endregion
