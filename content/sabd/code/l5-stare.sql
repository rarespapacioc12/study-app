-- #region solutie
DECLARE
  CURSOR c IS SELECT last_name FROM employees WHERE department_id = 90 ORDER BY employee_id;
  v_nume employees.last_name%TYPE;
  PROCEDURE p_stare(p_pas VARCHAR2) IS
    v_f VARCHAR2(4);  v_n VARCHAR2(4);
  BEGIN
    IF c%ISOPEN THEN
      v_f := CASE c%FOUND    WHEN TRUE THEN 'T' WHEN FALSE THEN 'F' ELSE 'NULL' END;
      v_n := CASE c%NOTFOUND WHEN TRUE THEN 'T' WHEN FALSE THEN 'F' ELSE 'NULL' END;
      DBMS_OUTPUT.PUT_LINE(RPAD(p_pas, 22) || 'ISOPEN=T FOUND=' || v_f ||
                           ' NOTFOUND=' || v_n || ' ROWCOUNT=' || c%ROWCOUNT);
    ELSE
      DBMS_OUTPUT.PUT_LINE(RPAD(p_pas, 22) || 'ISOPEN=F');
    END IF;
  END;
BEGIN
  p_stare('inainte de OPEN');
  OPEN c;
  p_stare('dupa OPEN');
  LOOP
    FETCH c INTO v_nume;
    p_stare('dupa FETCH');          -- și după cel care nu mai găsește linii
    EXIT WHEN c%NOTFOUND;
  END LOOP;
  CLOSE c;
  p_stare('dupa CLOSE');
END;
/
-- #endregion
