-- #region solutie
CREATE OR REPLACE PROCEDURE err_p3_pnu IS
  v NUMBER;
BEGIN
  v := 1 / 0;
END;
/
CREATE OR REPLACE PROCEDURE err_p2_pnu IS
BEGIN
  err_p3_pnu;
END;
/
CREATE OR REPLACE PROCEDURE err_p1_pnu IS
BEGIN
  err_p2_pnu;
END;
/
BEGIN
  err_p1_pnu;
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE('SQLCODE: ' || SQLCODE);
    DBMS_OUTPUT.PUT_LINE('SQLERRM: ' || SQLERRM);
    DBMS_OUTPUT.PUT_LINE('STACK:');
    DBMS_OUTPUT.PUT_LINE(DBMS_UTILITY.FORMAT_ERROR_STACK);
    DBMS_OUTPUT.PUT_LINE('BACKTRACE:');
    DBMS_OUTPUT.PUT_LINE(DBMS_UTILITY.FORMAT_ERROR_BACKTRACE);
END;
/
-- (*) UTL_CALL_STACK: aceleași informații, bucată cu bucată
BEGIN
  err_p1_pnu;
EXCEPTION
  WHEN OTHERS THEN
    FOR i IN 1 .. UTL_CALL_STACK.ERROR_DEPTH LOOP
      DBMS_OUTPUT.PUT_LINE('eroarea ' || i || ': ' || UTL_CALL_STACK.ERROR_NUMBER(i)
                           || ' ' || UTL_CALL_STACK.ERROR_MSG(i));
    END LOOP;
    FOR i IN 1 .. UTL_CALL_STACK.BACKTRACE_DEPTH LOOP
      DBMS_OUTPUT.PUT_LINE('nivelul ' || i || ': '
                           || NVL(UTL_CALL_STACK.BACKTRACE_UNIT(i), 'bloc anonim')
                           || ', linia ' || UTL_CALL_STACK.BACKTRACE_LINE(i));
    END LOOP;
END;
/
-- #endregion
