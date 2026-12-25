-- #region solutie
BEGIN
  DELETE FROM dep_pnu WHERE department_id = &p_cod;
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linii sterse');
END;
/
-- #endregion
