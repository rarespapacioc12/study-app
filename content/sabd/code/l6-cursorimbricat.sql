-- Lab 6, 3.4: OPEN ... FOR pe o cerere cu expresie cursor
-- #region solutie
DECLARE
  v_dep  SYS_REFCURSOR;
  v_ang  SYS_REFCURSOR;
  v_dept departments.department_name%TYPE;
  v_nume employees.last_name%TYPE;
BEGIN
  OPEN v_dep FOR
    SELECT d.department_name,
           CURSOR(SELECT e.last_name FROM employees e
                  WHERE e.department_id = d.department_id ORDER BY e.employee_id)
    FROM departments d ORDER BY d.department_id;
  FOR i IN 1..3 LOOP
    FETCH v_dep INTO v_dept, v_ang;
    EXIT WHEN v_dep%NOTFOUND;
    LOOP
      FETCH v_ang INTO v_nume;
      EXIT WHEN v_ang%NOTFOUND;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(v_dept || ': ' || v_ang%ROWCOUNT || ' angajati');
  END LOOP;
  CLOSE v_dep;
END;
/
-- Citirea dintr-un cursor imbricat dupa ce parintele a avansat
DECLARE
  v_dep    SYS_REFCURSOR;
  v_ang    SYS_REFCURSOR;
  v_vechi  SYS_REFCURSOR;
  v_dept   departments.department_name%TYPE;
  v_nume   employees.last_name%TYPE;
BEGIN
  OPEN v_dep FOR
    SELECT d.department_name,
           CURSOR(SELECT e.last_name FROM employees e
                  WHERE e.department_id = d.department_id ORDER BY e.employee_id)
    FROM departments d WHERE d.department_id IN (20, 30) ORDER BY d.department_id;
  FETCH v_dep INTO v_dept, v_ang;         -- Marketing
  v_vechi := v_ang;                       -- pastram legatura cu primul cursor imbricat
  FETCH v_dep INTO v_dept, v_ang;         -- Purchasing: v_ang este acum alt cursor
  FETCH v_ang INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('v_ang da acum din ' || v_dept || ': ' || v_nume);
  FETCH v_vechi INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('Cursorul vechi este inca deschis: ' || v_nume);
  CLOSE v_dep;                            -- abia acum se inchid cele imbricate
  FETCH v_vechi INTO v_nume;
EXCEPTION
  WHEN INVALID_CURSOR THEN
    DBMS_OUTPUT.PUT_LINE('Dupa CLOSE pe parinte: INVALID_CURSOR, ORA' || SQLCODE);
END;
/
-- #endregion
