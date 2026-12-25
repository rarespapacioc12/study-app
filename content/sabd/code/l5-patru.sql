-- #region solutie
DECLARE
  CURSOR c IS
    SELECT last_name, salary * 12 AS anual
    FROM   employees
    WHERE  department_id = 50
    ORDER  BY employee_id;
  v_ang c%ROWTYPE;
  PROCEDURE p_scrie(p_nume VARCHAR2, p_anual NUMBER) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_nume || ' are salariul anual ' || p_anual);
  END;
BEGIN
  DBMS_OUTPUT.PUT_LINE('1. LOOP cu EXIT WHEN c%NOTFOUND');
  OPEN c;
  LOOP
    FETCH c INTO v_ang;
    EXIT WHEN c%NOTFOUND;                -- imediat după FETCH
    p_scrie(v_ang.last_name, v_ang.anual);
  END LOOP;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('2. WHILE c%FOUND');
  OPEN c;
  FETCH c INTO v_ang;                    -- primul FETCH, înainte de buclă
  WHILE c%FOUND LOOP
    p_scrie(v_ang.last_name, v_ang.anual);
    FETCH c INTO v_ang;                  -- următorul, la sfârșitul buclei
  END LOOP;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('3. FOR r IN c');
  FOR r IN c LOOP                        -- OPEN, FETCH și CLOSE automate
    p_scrie(r.last_name, r.anual);
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('4. FOR r IN (SELECT ...)');
  FOR r IN (SELECT last_name, salary * 12 AS anual
            FROM   employees
            WHERE  department_id = 50
            ORDER  BY employee_id) LOOP
    p_scrie(r.last_name, r.anual);
  END LOOP;
END;
/
-- #endregion
