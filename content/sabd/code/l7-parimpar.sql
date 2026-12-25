-- Lab 7, 1.5: recursivitate reciproca, declaratie forward. Prima eroare este intentionata.
-- #region solutie
PROMPT Fara declaratie forward
DECLARE
  FUNCTION par(p_n NUMBER) RETURN BOOLEAN IS
  BEGIN
    IF p_n = 0 THEN RETURN TRUE; END IF;
    RETURN impar(p_n - 1);
  END par;
  FUNCTION impar(p_n NUMBER) RETURN BOOLEAN IS
  BEGIN
    IF p_n = 0 THEN RETURN FALSE; END IF;
    RETURN par(p_n - 1);
  END impar;
BEGIN
  NULL;
END;
/
PROMPT Cu declaratie forward
DECLARE
  FUNCTION impar(p_n NUMBER) RETURN BOOLEAN;           -- forward: doar antetul, cu ;

  FUNCTION par(p_n NUMBER) RETURN BOOLEAN IS
  BEGIN
    IF p_n = 0 THEN RETURN TRUE; END IF;
    RETURN impar(p_n - 1);
  END par;

  FUNCTION impar(p_n NUMBER) RETURN BOOLEAN IS
  BEGIN
    IF p_n = 0 THEN RETURN FALSE; END IF;
    RETURN par(p_n - 1);
  END impar;
BEGIN
  FOR i IN 0..5 LOOP
    DBMS_OUTPUT.PUT_LINE(i || CASE WHEN par(i) THEN ' este par' ELSE ' este impar' END);
  END LOOP;
END;
/
-- #endregion
