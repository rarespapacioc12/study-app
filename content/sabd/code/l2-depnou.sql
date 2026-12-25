-- #region solutie
BEGIN
  INSERT INTO dep_pnu (department_id, department_name, location_id)
  VALUES (:g_max_dep + 10, '&p_nume', NULL);
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linie inserata');
END;
/
SELECT * FROM dep_pnu WHERE department_id >= 270;
-- #endregion
