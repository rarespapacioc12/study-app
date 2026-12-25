@/w/code/l2-capcana.sql
-- dovada: conditia nu filtreaza nimic, deci coloana are prioritate
DECLARE
  employee_id employees.employee_id%TYPE := 176;
  v_nr        PLS_INTEGER;
BEGIN
  SELECT COUNT(*) INTO v_nr FROM employees WHERE employee_id = employee_id;
  DBMS_OUTPUT.PUT_LINE('linii gasite: ' || v_nr);
END;
/
-- varianta periculoasa: DELETE fara nicio eroare
DECLARE
  cod_tab NUMBER := 1;
BEGIN
  INSERT INTO org_tab_pnu SELECT LEVEL, 'x' FROM dual CONNECT BY LEVEL <= 5;
  DELETE FROM org_tab_pnu WHERE cod_tab = cod_tab;
  DBMS_OUTPUT.PUT_LINE('linii sterse: ' || SQL%ROWCOUNT);
  ROLLBACK;
END;
/
