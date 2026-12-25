-- #region solutie
DECLARE
  v_info info_pnu;
BEGIN
  SELECT info INTO v_info FROM dep_pnu WHERE department_id = 90;
  FOR i IN 1..v_info.COUNT LOOP
    DBMS_OUTPUT.PUT_LINE('(' || v_info(i).cod_ang || ', ' || v_info(i).job || ')');
  END LOOP;
END;
/
ROLLBACK;
-- #endregion
