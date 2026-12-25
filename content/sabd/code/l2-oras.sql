-- #region solutie
DECLARE
  v_oras locations.city%TYPE;
BEGIN
  SELECT l.city
  INTO   v_oras
  FROM   departments d JOIN locations l ON d.location_id = l.location_id
  WHERE  d.department_id = 30;
  DBMS_OUTPUT.PUT_LINE('Departamentul 30 este in ' || v_oras);
END;
/
-- #endregion
