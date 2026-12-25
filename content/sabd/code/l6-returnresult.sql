-- Lab 6, 4.4 (*): rezultat implicit catre client (12c+)
-- #region solutie
DECLARE
  v_c SYS_REFCURSOR;
BEGIN
  OPEN v_c FOR SELECT job_id, COUNT(*) AS nr FROM employees GROUP BY job_id ORDER BY job_id;
  DBMS_SQL.RETURN_RESULT(v_c);            -- fara variabila de legatura si fara CLOSE
END;
/
-- #endregion
