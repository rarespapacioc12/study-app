-- Lab 7, 3.2: o functie apelata in patru moduri
-- #region solutie
CREATE OR REPLACE FUNCTION nr_ang_dupa_pnu (p_dep IN emp_pnu.department_id%TYPE)
  RETURN NUMBER IS
  v_nr PLS_INTEGER;
BEGIN
  SELECT COUNT(*) INTO v_nr FROM emp_pnu
  WHERE  department_id = p_dep AND hire_date >= DATE '1996-01-01';
  RETURN v_nr;
END nr_ang_dupa_pnu;
/
VARIABLE g_nr NUMBER
-- 1. variabila de legatura
EXECUTE :g_nr := nr_ang_dupa_pnu(80)
PRINT g_nr
-- 2. CALL
CALL nr_ang_dupa_pnu(50) INTO :g_nr;
PRINT g_nr
-- 3. SELECT
SELECT nr_ang_dupa_pnu(80) AS nr FROM dual;
-- 4. bloc PL/SQL
DECLARE
  v_nr NUMBER;
BEGIN
  v_nr := nr_ang_dupa_pnu(50);
  DBMS_OUTPUT.PUT_LINE('Dep. 50: ' || v_nr);
  -- CALL este comanda SQL: intr-un bloc merge doar dinamic
  EXECUTE IMMEDIATE 'CALL nr_ang_dupa_pnu(80) INTO :x' USING OUT v_nr;
  DBMS_OUTPUT.PUT_LINE('Dep. 80, CALL dinamic: ' || v_nr);
END;
/
-- #endregion
SELECT department_id, COUNT(*) total, COUNT(CASE WHEN TO_NUMBER(TO_CHAR(hire_date, 'YYYY')) > 1995 THEN 1 END) dupa_1995
FROM employees WHERE department_id IN (50, 80) GROUP BY department_id ORDER BY 1;
