-- #region solutie
DECLARE
  e_copii_exista EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_copii_exista, -2292);
  v_nume dep_pnu.department_name%TYPE := '&p_nume';
BEGIN
  DELETE FROM dep_pnu WHERE department_name = v_nume;
  -- un DELETE fără linii nu este eroare: verificăm singuri
  IF SQL%ROWCOUNT = 0 THEN
    DBMS_OUTPUT.PUT_LINE(v_nume || ': nu exista acest departament');
  ELSE
    DBMS_OUTPUT.PUT_LINE(v_nume || ': sters');
  END IF;
EXCEPTION
  WHEN e_copii_exista THEN
    DBMS_OUTPUT.PUT_LINE(v_nume || ': are angajati, nu poate fi sters');
END;
/
-- #endregion
