-- #region solutie
DECLARE
  v_nume emp_pnu.last_name%TYPE;
  v_data emp_pnu.hire_date%TYPE;
  v_cod  erori_pnu.cod%TYPE;
  v_msg  erori_pnu.mesaj%TYPE;
BEGIN
  SELECT last_name, hire_date
  INTO   v_nume, v_data
  FROM   emp_pnu
  WHERE  department_id = &p_cod
  AND    hire_date = (SELECT MAX(hire_date) FROM emp_pnu WHERE department_id = &p_cod);
  DBMS_OUTPUT.PUT_LINE('Cel mai recent: ' || v_nume || ', ' || TO_CHAR(v_data, 'DD-MM-YYYY'));
EXCEPTION
  WHEN OTHERS THEN
    -- SQLCODE și SQLERRM nu pot apărea direct în comanda SQL
    v_cod := SQLCODE;
    v_msg := SUBSTR(SQLERRM, 1, 100);
    INSERT INTO erori_pnu VALUES (v_cod, v_msg);
    DBMS_OUTPUT.PUT_LINE('Eroare memorata: ' || v_cod);
END;
/
-- #endregion
