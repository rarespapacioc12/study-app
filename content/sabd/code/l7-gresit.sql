-- Lab 7, 4.2: o procedura cu eroare de compilare, gasita si corectata
-- #region solutie
CREATE OR REPLACE PROCEDURE gresit_pnu IS
  v_x emp_pnu.salary%TYPE;
BEGIN
  SELECT salariu INTO v_x FROM emp_pnu WHERE employee_id = 100;   -- coloana corecta este salary
  DBMS_OUTPUT.PUT_LINE('Salariul: ' || v_x);
END gresit_pnu;
/
SHOW ERRORS
SELECT line, position, text FROM user_errors WHERE name = 'GRESIT_PNU' ORDER BY sequence;
SELECT status FROM user_objects WHERE object_name = 'GRESIT_PNU';
-- Apelul dinamic permite prinderea erorii; EXECUTE gresit_pnu afiseaza acelasi PLS-00905
BEGIN
  EXECUTE IMMEDIATE 'BEGIN gresit_pnu; END;';
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Executie: ' || REGEXP_SUBSTR(SQLERRM, 'PLS-\d+'));
END;
/
CREATE OR REPLACE PROCEDURE gresit_pnu IS
  v_x emp_pnu.salary%TYPE;
BEGIN
  SELECT salary INTO v_x FROM emp_pnu WHERE employee_id = 100;
  DBMS_OUTPUT.PUT_LINE('Salariul: ' || v_x);
END gresit_pnu;
/
SHOW ERRORS
SELECT status FROM user_objects WHERE object_name = 'GRESIT_PNU';
EXECUTE gresit_pnu
-- #endregion
