-- Lab 6, 1.1: cursor puternic, deschis cu una din trei cereri
-- #region solutie
DECLARE
  TYPE t_emp IS REF CURSOR RETURN emp_pnu%ROWTYPE;   -- tip puternic: coloanele sunt fixate
  v_c   t_emp;
  v_emp emp_pnu%ROWTYPE;
  v_opt NUMBER := &p_opt;
BEGIN
  IF v_opt = 1 THEN
    OPEN v_c FOR SELECT * FROM emp_pnu;
  ELSIF v_opt = 2 THEN
    OPEN v_c FOR SELECT * FROM emp_pnu WHERE salary BETWEEN 10000 AND 20000;
  ELSIF v_opt = 3 THEN
    OPEN v_c FOR SELECT * FROM emp_pnu WHERE EXTRACT(YEAR FROM hire_date) = 1990;
  ELSE
    DBMS_OUTPUT.PUT_LINE('Optiune invalida: ' || v_opt);
    RETURN;                                          -- altfel FETCH ar da ORA-01001
  END IF;
  LOOP
    FETCH v_c INTO v_emp;
    EXIT WHEN v_c%NOTFOUND;
    -- aici se prelucreaza linia: v_emp.last_name, v_emp.salary ...
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Optiunea ' || v_opt || ': ' || v_c%ROWCOUNT || ' linii');  -- inainte de CLOSE
  CLOSE v_c;
END;
/
-- #endregion
