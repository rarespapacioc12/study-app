-- #region solutie
VARIABLE g_mesaj VARCHAR2(100)
DECLARE
  v_val emp_pnu.salary%TYPE := &p_val;
  v_nr  NUMBER;
  e_nimeni   EXCEPTION;
  e_mai_mult EXCEPTION;
BEGIN
  SELECT COUNT(DISTINCT department_id) INTO v_nr
  FROM   emp_pnu
  WHERE  salary IN (v_val - 1000, v_val + 1000);
  IF v_nr = 0 THEN
    RAISE e_nimeni;
  ELSIF v_nr > 1 THEN
    RAISE e_mai_mult;
  END IF;
  :g_mesaj := 'un singur departament';
EXCEPTION
  WHEN e_nimeni   THEN :g_mesaj := 'niciun departament';
  WHEN e_mai_mult THEN :g_mesaj := v_nr || ' departamente';
END;
/
PRINT g_mesaj
-- Fără excepții
DECLARE
  v_val emp_pnu.salary%TYPE := &p_val;
  v_nr  NUMBER;
BEGIN
  SELECT COUNT(DISTINCT department_id) INTO v_nr
  FROM   emp_pnu
  WHERE  salary IN (v_val - 1000, v_val + 1000);
  IF v_nr = 0 THEN
    :g_mesaj := 'niciun departament';
  ELSIF v_nr = 1 THEN
    :g_mesaj := 'un singur departament';
  ELSE
    :g_mesaj := v_nr || ' departamente';
  END IF;
END;
/
PRINT g_mesaj
-- #endregion
