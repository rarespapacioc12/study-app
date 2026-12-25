-- #region solutie
SET SERVEROUTPUT ON
BEGIN
  DBMS_OUTPUT.PUT_LINE('Salut, Oracle 19c!');
END;
/
-- (a) invalid: nicio instructiune intre BEGIN si END
BEGIN END;
/
-- (b) invalid: lipseste BEGIN
DECLARE v INTEGER; END;
/
-- (c) invalid: DECLARE poate fi gol, dar corpul nu
DECLARE BEGIN END;
/
-- (d) valid: afiseaza o linie goala, pentru ca v este NULL
DECLARE v NUMBER; BEGIN DBMS_OUTPUT.PUT_LINE(v); END;
/
-- cel mai mic bloc valid
BEGIN NULL; END;
/
-- #endregion
