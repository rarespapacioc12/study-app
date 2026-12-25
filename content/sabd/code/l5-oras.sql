-- #region solutie
DECLARE
  CURSOR c (p_loc dep_pnu.location_id%TYPE) IS
    SELECT d.department_name, l.city
    FROM   dep_pnu d JOIN loc_pnu l ON l.location_id = d.location_id
    WHERE  d.location_id = p_loc
    FOR UPDATE OF d.department_name;                -- blochează doar dep_pnu
BEGIN
  FOR r IN c(&p_loc) LOOP
    UPDATE dep_pnu
    SET    department_name = r.department_name || ' ' || r.city
    WHERE  CURRENT OF c;
  END LOOP;
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE(REPLACE(SQLERRM, '"' || USER || '".'));
END;
/
SELECT department_id, department_name, LENGTH(department_name) AS lungime
FROM   dep_pnu
WHERE  location_id = &p_loc
ORDER  BY department_id;
ROLLBACK;
-- #endregion
