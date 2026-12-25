-- #region solutie
CREATE OR REPLACE PACKAGE oras_pkg_pnu AS
  CURSOR c_ang (p_sal NUMBER) RETURN emp_pnu%ROWTYPE;      -- doar antetul
  FUNCTION  sal_max_oras (p_oras IN loc_pnu.city%TYPE) RETURN emp_pnu.salary%TYPE;
  PROCEDURE afiseaza (p_oras IN loc_pnu.city%TYPE);
END oras_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY oras_pkg_pnu AS
  CURSOR c_ang (p_sal NUMBER) RETURN emp_pnu%ROWTYPE IS
    SELECT * FROM emp_pnu WHERE salary >= p_sal ORDER BY salary DESC, employee_id;

  FUNCTION sal_max_oras (p_oras IN loc_pnu.city%TYPE) RETURN emp_pnu.salary%TYPE IS
    v_max emp_pnu.salary%TYPE;
  BEGIN
    SELECT MAX(e.salary) INTO v_max
    FROM   emp_pnu e
    JOIN   dep_pnu d ON d.department_id = e.department_id
    JOIN   loc_pnu l ON l.location_id = d.location_id
    WHERE  l.city = p_oras;
    IF v_max IS NULL THEN                  -- MAX nu ridică NO_DATA_FOUND
      RAISE_APPLICATION_ERROR(-20330, 'niciun angajat in ' || p_oras);
    END IF;
    RETURN v_max;
  END sal_max_oras;

  PROCEDURE afiseaza (p_oras IN loc_pnu.city%TYPE) IS
    v_max emp_pnu.salary%TYPE := sal_max_oras(p_oras);
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_oras || ': salariul maxim ' || v_max);
    FOR r IN c_ang(v_max) LOOP
      DBMS_OUTPUT.PUT_LINE('  ' || r.last_name || ' ' || r.salary);
    END LOOP;
  END afiseaza;
END oras_pkg_pnu;
/
EXEC oras_pkg_pnu.afiseaza('Seattle')
EXEC oras_pkg_pnu.afiseaza('Oxford')
EXEC oras_pkg_pnu.afiseaza('Sydney')
-- cursorul public, folosit din exterior
BEGIN
  FOR r IN oras_pkg_pnu.c_ang(17000) LOOP
    DBMS_OUTPUT.PUT_LINE(r.employee_id || ' ' || r.last_name);
  END LOOP;
END;
/
-- #endregion
