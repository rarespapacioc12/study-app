-- Lab 7, 3.5: functie recursiva
-- #region solutie
CREATE OR REPLACE FUNCTION permutari_pnu (p_n IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_n < 0 THEN
    RAISE_APPLICATION_ERROR(-20400, 'Argument negativ: ' || p_n);
  END IF;
  IF p_n = 0 THEN
    RETURN 1;                                          -- conditia de oprire
  END IF;
  RETURN p_n * permutari_pnu(p_n - 1);
END permutari_pnu;
/
SELECT permutari_pnu(0) AS p0, permutari_pnu(5) AS p5, permutari_pnu(10) AS p10 FROM dual;
-- #endregion
DECLARE
  v_x NUMBER;
BEGIN
  SELECT permutari_pnu(-3) INTO v_x FROM dual;
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SUBSTR(SQLERRM, 1, INSTR(SQLERRM || CHR(10), CHR(10)) - 1));
END;
/
