-- Lab 6, 1.4: restrictiile variabilelor cursor, verificate pe rand. Erorile sunt intentionate.
-- #region solutie
PROMPT 1. Atribuirea NULL: se accepta
DECLARE
  v_c1 SYS_REFCURSOR;
BEGIN
  OPEN v_c1 FOR SELECT last_name FROM employees;
  v_c1 := NULL;
  DBMS_OUTPUT.PUT_LINE(CASE WHEN v_c1 IS NULL THEN 'v_c1 este NULL' END);
END;
/
PROMPT 2. Compararea a doua variabile cursor: eroare la compilare
DECLARE
  v_c1 SYS_REFCURSOR;
  v_c2 SYS_REFCURSOR;
BEGIN
  IF v_c1 = v_c2 THEN
    NULL;
  END IF;
END;
/
PROMPT 3. FOR r IN variabila_cursor: eroare la compilare
DECLARE
  v_c1 SYS_REFCURSOR;
BEGIN
  OPEN v_c1 FOR SELECT last_name FROM employees;
  FOR r IN v_c1 LOOP
    NULL;
  END LOOP;
END;
/
PROMPT 4. Atribuirea v_c2 := v_c1: acelasi cursor, doua nume
DECLARE
  v_c1 SYS_REFCURSOR;
  v_c2 SYS_REFCURSOR;
  v_id employees.employee_id%TYPE;
BEGIN
  OPEN v_c1 FOR SELECT employee_id FROM employees ORDER BY employee_id;
  v_c2 := v_c1;
  FETCH v_c1 INTO v_id;
  FETCH v_c2 INTO v_id;                       -- continua de unde a ramas v_c1
  DBMS_OUTPUT.PUT_LINE('A doua linie: ' || v_id || ', ROWCOUNT v_c1 = ' || v_c1%ROWCOUNT);
  CLOSE v_c2;
  DBMS_OUTPUT.PUT_LINE('Dupa CLOSE v_c2, v_c1 este ' || CASE WHEN v_c1%ISOPEN THEN 'deschis' ELSE 'inchis' END);
END;
/
-- #endregion
