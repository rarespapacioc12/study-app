-- #region solutie
-- 1. Excepția nu este tratată
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (305, 'Test');
  RAISE_APPLICATION_ERROR(-20001, 'eroare voita');
END;
/
SELECT COUNT(*) AS netratata FROM dep_pnu WHERE department_id = 305;
-- 2. Excepția este tratată
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (305, 'Test');
  RAISE_APPLICATION_ERROR(-20001, 'eroare voita');
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('tratat: ' || SQLERRM);
END;
/
SELECT COUNT(*) AS tratata FROM dep_pnu WHERE department_id = 305;
ROLLBACK;
-- #endregion
