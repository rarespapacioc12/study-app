-- #region solutie
BEGIN
  FOR i IN 1..20 LOOP
    CONTINUE WHEN MOD(i, 2) = 0;
    DBMS_OUTPUT.PUT(i || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
