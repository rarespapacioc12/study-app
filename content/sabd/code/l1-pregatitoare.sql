-- #region solutie
-- 1. numele angajatului cu codul citit
DECLARE
  v_nr   PLS_INTEGER;
  v_nume employees.last_name%TYPE;
BEGIN
  SELECT COUNT(*) INTO v_nr FROM employees WHERE employee_id = &p_cod;
  IF v_nr = 0 THEN
    DBMS_OUTPUT.PUT_LINE('Nu exista angajatul &p_cod');
  ELSE
    SELECT last_name INTO v_nume FROM employees WHERE employee_id = &p_cod;
    DBMS_OUTPUT.PUT_LINE('Angajatul &p_cod: ' || v_nume);
  END IF;
END;
/
-- 2. salariul angajatului cu numele citit
DECLARE
  v_nr      PLS_INTEGER;
  v_salariu employees.salary%TYPE;
BEGIN
  SELECT COUNT(*) INTO v_nr
  FROM   employees WHERE UPPER(last_name) = UPPER('&p_nume');
  IF v_nr = 0 THEN
    DBMS_OUTPUT.PUT_LINE('Nu exista angajatul &p_nume');
  ELSIF v_nr > 1 THEN
    DBMS_OUTPUT.PUT_LINE(v_nr || ' angajati se numesc &p_nume');
  ELSE
    SELECT salary INTO v_salariu
    FROM   employees WHERE UPPER(last_name) = UPPER('&p_nume');
    DBMS_OUTPUT.PUT_LINE('&p_nume are salariul ' || v_salariu);
  END IF;
END;
/
-- #endregion
