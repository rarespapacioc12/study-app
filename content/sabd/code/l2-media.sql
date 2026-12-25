-- #region solutie
DECLARE
  v_media_sal employees.salary%TYPE;
  v_dept      NUMBER := 50;
BEGIN
  SELECT AVG(salary)
  INTO   v_media_sal
  FROM   employees
  WHERE  department_id = v_dept;
  DBMS_OUTPUT.PUT_LINE('Media in departamentul ' || v_dept || ': ' || v_media_sal);
END;
/
-- #endregion
