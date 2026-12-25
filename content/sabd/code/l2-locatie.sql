-- #region solutie
DECLARE
  v_cod     dep_pnu.department_id%TYPE := &p_cod;
  v_locatie dep_pnu.location_id%TYPE   := &p_loc;
  v_nume    dep_pnu.department_name%TYPE;
BEGIN
  UPDATE dep_pnu
  SET    location_id = v_locatie
  WHERE  department_id = v_cod
  RETURNING department_name INTO v_nume;
  IF SQL%NOTFOUND THEN
    DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_cod || ' nu exista');
  ELSE
    DBMS_OUTPUT.PUT_LINE(v_cod || ' ' || v_nume || ' ' || v_locatie);
  END IF;
END;
/
-- #endregion
