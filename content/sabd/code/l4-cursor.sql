-- #region solutie
DECLARE
  CURSOR c IS
    SELECT last_name, salary * 12 AS salariu_anual     -- expresia are nevoie de alias
    FROM   employees
    WHERE  department_id = 50
    ORDER  BY last_name, employee_id;
  v_ang c%ROWTYPE;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_ang;
    EXIT WHEN c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_ang.last_name || ': ' || v_ang.salariu_anual);
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Angajati: ' || c%ROWCOUNT);    -- înainte de CLOSE
  CLOSE c;
END;
/
-- #endregion
