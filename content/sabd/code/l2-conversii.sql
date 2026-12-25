-- #region solutie
DECLARE
  v_data DATE;
  v_text VARCHAR2(10);
  v_nr   NUMBER;
BEGIN
  DBMS_OUTPUT.PUT_LINE('10' + 5);               -- sirul devine numar
  DBMS_OUTPUT.PUT_LINE('10' || 5);              -- numarul devine sir
  v_data := TO_DATE('15-03-2024', 'DD-MM-YYYY');
  DBMS_OUTPUT.PUT_LINE(TO_CHAR(v_data, 'YYYY/MM/DD'));
  v_text := 'abc';
  v_nr   := v_text + 1;                         -- ORA-06502
  DBMS_OUTPUT.PUT_LINE('nu se ajunge aici');
END;
/
-- #endregion
