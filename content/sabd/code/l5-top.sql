-- #region solutie
-- o singură dată:  CREATE TABLE top_salarii_pnu (salary NUMBER(8,2));
DECLARE
  CURSOR c IS SELECT salary FROM employees ORDER BY salary DESC;
  v_sal employees.salary%TYPE;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_sal;
    EXIT WHEN c%NOTFOUND OR c%ROWCOUNT > &p_num;
    INSERT INTO top_salarii_pnu VALUES (v_sal);
  END LOOP;
  CLOSE c;
END;
/
SELECT salary FROM top_salarii_pnu ORDER BY salary DESC;
DELETE FROM top_salarii_pnu;
-- #endregion
