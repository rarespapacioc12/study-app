-- #region solutie
DECLARE
  v_dep emp_pnu.department_id%TYPE := &p_dep;
  CURSOR c IS
    SELECT last_name, salary
    FROM   emp_pnu
    WHERE  department_id = v_dep
    ORDER  BY salary, employee_id
    FOR UPDATE OF salary;
  v_nou emp_pnu.salary%TYPE;
BEGIN
  IF v_dep NOT IN (20, 60, 80, 100) THEN
    DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_dep || ' nu este valid');
    RETURN;
  END IF;
  FOR r IN c LOOP
    v_nou := CASE
               WHEN r.salary < 6500   THEN r.salary * 1.20
               WHEN r.salary <= 9500  THEN r.salary * 1.15     -- 6500 și 9500 intră aici
               WHEN r.salary <= 12000 THEN r.salary * 1.08     -- 12000 intră aici
               ELSE r.salary * 1.03
             END;
    UPDATE emp_pnu SET salary = v_nou WHERE CURRENT OF c;
    DBMS_OUTPUT.PUT_LINE(RPAD(r.last_name, 12) || r.salary || ' -> ' || v_nou);
  END LOOP;
END;
/
ROLLBACK;
-- #endregion
