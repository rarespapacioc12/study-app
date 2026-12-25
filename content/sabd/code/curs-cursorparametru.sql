-- Curs 6, slide 6: cursor transmis intre subprograme
-- #region solutie
DECLARE
  v_c SYS_REFCURSOR;

  -- producator: deschide cursorul
  PROCEDURE deschide(p_dep IN employees.department_id%TYPE, p_c OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_c FOR SELECT last_name, salary FROM employees
                 WHERE department_id = p_dep ORDER BY employee_id;
  END;

  -- producator sub forma de functie
  FUNCTION peste(p_sal IN employees.salary%TYPE) RETURN SYS_REFCURSOR IS
    v_r SYS_REFCURSOR;
  BEGIN
    OPEN v_r FOR SELECT last_name, salary FROM employees
                 WHERE salary > p_sal ORDER BY salary DESC, employee_id;
    RETURN v_r;
  END;

  -- consumator: nu stie ce cerere este in spate
  PROCEDURE afiseaza(p_titlu IN VARCHAR2, p_c IN SYS_REFCURSOR) IS
    v_nume employees.last_name%TYPE;
    v_sal  employees.salary%TYPE;
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_titlu);
    LOOP
      FETCH p_c INTO v_nume, v_sal;
      EXIT WHEN p_c%NOTFOUND;
      DBMS_OUTPUT.PUT_LINE('  ' || v_nume || ' ' || v_sal);
    END LOOP;
    CLOSE p_c;
  END;
BEGIN
  deschide(90, v_c);
  afiseaza('Departamentul 90', v_c);
  v_c := peste(13500);
  afiseaza('Peste 13500', v_c);
END;
/
-- #endregion
