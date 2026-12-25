-- #region solutie
DECLARE
  CURSOR c_cu IS                               -- doar departamentele cu angajați
    SELECT d.department_name, ROUND(AVG(e.salary), 2) AS media
    FROM   departments d JOIN employees e ON e.department_id = d.department_id
    GROUP  BY d.department_id, d.department_name
    ORDER  BY d.department_id;
  CURSOR c_toate IS                            -- toate departamentele
    SELECT d.department_name, ROUND(AVG(e.salary), 2) AS media
    FROM   departments d LEFT JOIN employees e ON e.department_id = d.department_id
    GROUP  BY d.department_id, d.department_name
    ORDER  BY d.department_id;
BEGIN
  FOR r IN c_cu LOOP
    DBMS_OUTPUT.PUT_LINE('In departamentul ' || r.department_name || ' media salariilor este ' || r.media || '.');
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('--- si cele fara angajati ---');
  FOR r IN c_toate LOOP
    IF r.media IS NULL THEN
      DBMS_OUTPUT.PUT_LINE('Departamentul ' || r.department_name || ' nu are angajati.');
    ELSE
      DBMS_OUTPUT.PUT_LINE('In departamentul ' || r.department_name || ' media salariilor este ' || r.media || '.');
    END IF;
  END LOOP;
END;
/
-- #endregion
