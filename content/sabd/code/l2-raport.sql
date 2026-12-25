-- #region solutie
DECLARE
  v_dep   departments.department_id%TYPE := &p_dep;
  v_nr    PLS_INTEGER;
  v_media NUMBER(8,2);
  v_max   employees.salary%TYPE;
  v_nume  employees.last_name%TYPE;
BEGIN
  SELECT COUNT(*), AVG(salary), MAX(salary)
  INTO   v_nr, v_media, v_max
  FROM   employees
  WHERE  department_id = v_dep;
  IF v_nr = 0 THEN
    DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_dep || ' nu are angajati');
  ELSE
    IF v_nr > 30 THEN
      DBMS_OUTPUT.PUT_LINE('Departament mare: ' || v_nr || ' angajati');
    ELSIF v_nr >= 10 THEN
      DBMS_OUTPUT.PUT_LINE('Departament mediu: ' || v_nr || ' angajati');
    ELSE
      DBMS_OUTPUT.PUT_LINE('Departament mic: ' || v_nr || ' angajati');
    END IF;
    DBMS_OUTPUT.PUT_LINE('Media salariilor: ' || v_media);
    -- la egalitate alegem codul cel mai mic, ca sa primim exact o linie
    SELECT last_name INTO v_nume
    FROM   employees
    WHERE  employee_id = (SELECT MIN(employee_id) FROM employees
                          WHERE  department_id = v_dep AND salary = v_max);
    DBMS_OUTPUT.PUT_LINE('Cel mai mare salariu: ' || v_nume || ', ' || v_max);
  END IF;
END;
/
-- #endregion
