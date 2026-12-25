-- #region solutie
-- a) invalid: corp gol
BEGIN
END;
/
-- b) invalid: lipseste BEGIN
DECLARE
  v_amount INTEGER(10);
END;
/
-- c) invalid: corp gol
DECLARE
BEGIN
END;
/
-- d) valid: afiseaza o linie goala
DECLARE
  v_amount INTEGER(10);
BEGIN
  DBMS_OUTPUT.PUT_LINE(v_amount);
END;
/
-- INTEGER(10) limiteaza la 10 cifre
DECLARE
  v_amount INTEGER(10) := 9999999999;
BEGIN
  DBMS_OUTPUT.PUT_LINE(v_amount);
  v_amount := 12345678901;
END;
/
-- #endregion
