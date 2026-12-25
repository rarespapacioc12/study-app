-- #region solutie
DECLARE
  CURSOR c (p_loc dep_pnu.location_id%TYPE) IS
    SELECT department_id, location_id
    FROM   dep_pnu
    WHERE  location_id = p_loc
    FOR UPDATE OF location_id;
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN c(&p_loc) LOOP
    UPDATE dep_pnu SET location_id = &p_loc_noua WHERE CURRENT OF c;
    v_nr := v_nr + SQL%ROWCOUNT;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Departamente mutate: ' || v_nr);
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE(REPLACE(SQLERRM, USER || '.'));      -- mesajul, fără numele schemei
END;
/
SELECT location_id, COUNT(*) AS nr_dep
FROM   dep_pnu
WHERE  location_id IN (&p_loc, &p_loc_noua)
GROUP  BY location_id
ORDER  BY location_id;
ROLLBACK;
-- #endregion
