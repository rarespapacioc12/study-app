-- #region solutie
DECLARE
  v_suma NUMBER;
BEGIN
  SELECT SUM(salary)
  INTO   v_suma
  FROM   employees
  WHERE  UPPER(job_id) = UPPER('&p_job');
  IF v_suma IS NULL THEN
    DBMS_OUTPUT.PUT_LINE('Niciun angajat cu jobul &p_job');
  ELSE
    DBMS_OUTPUT.PUT_LINE('Suma salariilor pentru &p_job: ' || v_suma);
  END IF;
END;
/
-- #endregion
