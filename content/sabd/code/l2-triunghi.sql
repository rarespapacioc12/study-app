-- #region solutie
BEGIN
  <<extern>>
  FOR i IN 1..5 LOOP
    <<intern>>
    FOR j IN 1..i LOOP
      EXIT extern WHEN i * j > 12;
      DBMS_OUTPUT.PUT(i * j || ' ');
    END LOOP intern;
    DBMS_OUTPUT.NEW_LINE;
  END LOOP extern;
  DBMS_OUTPUT.NEW_LINE;   -- inchide linia intrerupta de EXIT
END;
/
-- #endregion
