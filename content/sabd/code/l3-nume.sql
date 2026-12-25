-- #region solutie
DECLARE
  TYPE t_nume IS TABLE OF emp_pnu.last_name%TYPE;
  v_nume t_nume := t_nume();
BEGIN
  FOR r IN (SELECT last_name FROM emp_pnu
            WHERE  department_id = 50
            ORDER  BY employee_id
            FETCH  FIRST 10 ROWS ONLY) LOOP
    v_nume.EXTEND;
    v_nume(v_nume.LAST) := r.last_name;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE(v_nume.COUNT || ' nume, primul ' || v_nume(v_nume.FIRST)
                       || ', ultimul ' || v_nume(v_nume.LAST));
END;
/
-- #endregion
