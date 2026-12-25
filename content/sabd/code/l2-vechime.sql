-- #region solutie
-- cu bucla FOR
DECLARE
  v_cod  emp_pnu.employee_id%TYPE := &p_cod;
  v_ani  PLS_INTEGER;
  v_text emp_pnu.vechime%TYPE;
BEGIN
  SELECT TRUNC(MONTHS_BETWEEN(SYSDATE, hire_date) / 12)
  INTO   v_ani
  FROM   emp_pnu
  WHERE  employee_id = v_cod;
  FOR i IN 1..v_ani LOOP
    v_text := v_text || '#';
  END LOOP;
  UPDATE emp_pnu SET vechime = v_text WHERE employee_id = v_cod;
END;
/
-- cu RPAD, fara bucla
BEGIN
  UPDATE emp_pnu
  SET    vechime = RPAD('#', TRUNC(MONTHS_BETWEEN(SYSDATE, hire_date) / 12), '#')
  WHERE  employee_id = &p_cod;
END;
/
-- #endregion
