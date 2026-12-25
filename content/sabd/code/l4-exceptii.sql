-- #region solutie
DECLARE
  e_bulk EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_bulk, -24381);
  TYPE t_nr IS TABLE OF NUMBER;
  v_id  t_nr := t_nr(100, 101, 102);
  v_sal t_nr := t_nr(25000, -1, 18000);
BEGIN
  FORALL i IN 1..v_id.COUNT SAVE EXCEPTIONS
    UPDATE emp_pnu SET salary = v_sal(i) WHERE employee_id = v_id(i);
  DBMS_OUTPUT.PUT_LINE('Fara erori: ' || SQL%ROWCOUNT || ' linii');
EXCEPTION
  WHEN e_bulk THEN
    DBMS_OUTPUT.PUT_LINE('Linii actualizate: ' || SQL%ROWCOUNT);
    FOR j IN 1..SQL%BULK_EXCEPTIONS.COUNT LOOP
      DBMS_OUTPUT.PUT_LINE('Iteratia ' || SQL%BULK_EXCEPTIONS(j).ERROR_INDEX || ': ' ||
        SQLERRM(-SQL%BULK_EXCEPTIONS(j).ERROR_CODE));
    END LOOP;
END;
/
SELECT employee_id, salary FROM emp_pnu WHERE employee_id IN (100, 101, 102) ORDER BY employee_id;
-- ce constrângere a oprit valoarea -1
SELECT constraint_name, search_condition
FROM   user_constraints
WHERE  table_name = 'EMP_PNU' AND constraint_type = 'C' AND constraint_name LIKE 'CK%';
ROLLBACK;
-- #endregion
