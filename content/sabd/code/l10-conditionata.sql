-- #region solutie
ALTER SESSION SET PLSQL_CCFLAGS = 'debug:TRUE';
CREATE OR REPLACE PROCEDURE test_cc_pnu IS
BEGIN
  $IF $$debug $THEN
    DBMS_OUTPUT.PUT_LINE('debug: ' || $$PLSQL_UNIT || ', linia ' || $$PLSQL_LINE);
  $END
  DBMS_OUTPUT.PUT_LINE('executie');
END;
/
EXEC test_cc_pnu
ALTER SESSION SET PLSQL_CCFLAGS = 'debug:FALSE';
ALTER PROCEDURE test_cc_pnu COMPILE;
EXEC test_cc_pnu
ALTER SESSION SET PLSQL_CCFLAGS = '';
-- #endregion
