-- #region solutie
DECLARE
  CURSOR c IS
    SELECT last_name, first_name FROM employees ORDER BY last_name, first_name;
  v_ang c%ROWTYPE;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_ang;
    EXIT WHEN c%ROWCOUNT > 5 OR c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(c%ROWCOUNT || '. ' || v_ang.last_name || ' ' || v_ang.first_name);
  END LOOP;
  CLOSE c;
END;
/
-- ROWNUM corect: sortarea se face în subcerere
SELECT last_name, first_name
FROM   (SELECT last_name, first_name FROM employees ORDER BY last_name, first_name)
WHERE  ROWNUM <= 5;
-- #endregion
