-- #region solutie
DECLARE
  v_nume    dep_pnu.department_name%TYPE;
  v_manager dep_pnu.manager_id%TYPE;
BEGIN
  SELECT department_name, manager_id
  INTO   v_nume, v_manager
  FROM   dep_pnu
  WHERE  location_id = &p_locatie;
  INSERT INTO mesaje_pnu VALUES (v_nume || ' - manager ' || v_manager);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    INSERT INTO mesaje_pnu VALUES ('nici un departament');
  WHEN TOO_MANY_ROWS THEN
    INSERT INTO mesaje_pnu VALUES ('mai multe departamente');
  WHEN OTHERS THEN
    INSERT INTO mesaje_pnu VALUES ('alte erori au aparut');
END;
/
-- #endregion
