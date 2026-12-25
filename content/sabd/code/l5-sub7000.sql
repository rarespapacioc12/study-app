-- #region solutie
DECLARE
  CURSOR c IS
    SELECT last_name, salary
    FROM   employees
    WHERE  salary < 7000
    ORDER  BY salary, last_name, employee_id;
  v_nume employees.last_name%TYPE;
  v_sal  employees.salary%TYPE;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_nume, v_sal;
    EXIT WHEN c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE('-Salariatul ' || v_nume || ' castiga ' || v_sal || '-');
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Linii: ' || c%ROWCOUNT);
  CLOSE c;
END;
/
-- #endregion
