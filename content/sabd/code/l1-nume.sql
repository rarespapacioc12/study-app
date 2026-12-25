-- #region solutie
-- varianta directa: merge doar daca numele este unic
DECLARE
  v_salariu employees.salary%TYPE;
BEGIN
  SELECT salary INTO v_salariu
  FROM   employees
  WHERE  UPPER(last_name) = UPPER('&p_nume');
  DBMS_OUTPUT.PUT_LINE('&p_nume: ' || v_salariu);
END;
/
-- varianta sigura: numaram intai liniile
DECLARE
  v_nr      PLS_INTEGER;
  v_salariu employees.salary%TYPE;
BEGIN
  SELECT COUNT(*) INTO v_nr
  FROM   employees
  WHERE  UPPER(last_name) = UPPER('&p_nume');
  IF v_nr = 1 THEN
    SELECT salary INTO v_salariu
    FROM   employees
    WHERE  UPPER(last_name) = UPPER('&p_nume');
    DBMS_OUTPUT.PUT_LINE('&p_nume: ' || v_salariu);
  ELSE
    DBMS_OUTPUT.PUT_LINE('&p_nume: ' || v_nr || ' angajati, nu pot alege unul');
  END IF;
END;
/
-- #endregion
