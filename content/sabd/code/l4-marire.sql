-- #region solutie
DECLARE
  TYPE t_coduri IS VARRAY(60) OF emp_pnu.employee_id%TYPE;
  v_coduri t_coduri;                     -- BULK COLLECT o inițializează
BEGIN
  SELECT employee_id BULK COLLECT INTO v_coduri
  FROM   emp_pnu
  WHERE  department_id = 50 AND salary < 5000;
  FORALL i IN 1..v_coduri.COUNT
    UPDATE emp_pnu SET salary = salary * 1.1 WHERE employee_id = v_coduri(i);
  DBMS_OUTPUT.PUT_LINE('Linii actualizate: ' || SQL%ROWCOUNT);
  DBMS_OUTPUT.PUT_LINE('Iteratia 1: ' || SQL%BULK_ROWCOUNT(1));
END;
/
ROLLBACK;
-- #endregion
