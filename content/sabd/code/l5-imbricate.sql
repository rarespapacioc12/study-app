-- #region solutie
DECLARE
  CURSOR c_dep IS
    SELECT department_id, department_name
    FROM   departments
    WHERE  department_id < 100
    ORDER  BY department_id;
  CURSOR c_ang (p_dep departments.department_id%TYPE) IS
    SELECT j.job_title, e.hire_date, e.salary
    FROM   employees e JOIN jobs j ON j.job_id = e.job_id
    WHERE  e.department_id = p_dep AND e.employee_id < 110
    ORDER  BY e.employee_id;
  v_ang c_ang%ROWTYPE;
BEGIN
  FOR d IN c_dep LOOP
    DBMS_OUTPUT.PUT_LINE(d.department_id || ' ' || d.department_name);
    OPEN c_ang(d.department_id);
    LOOP
      FETCH c_ang INTO v_ang;
      EXIT WHEN c_ang%NOTFOUND;
      DBMS_OUTPUT.PUT_LINE('  ' || v_ang.job_title || ', ' || TO_CHAR(v_ang.hire_date, 'DD-MM-YYYY') || ', ' || v_ang.salary);
    END LOOP;
    IF c_ang%ROWCOUNT = 0 THEN                 -- înainte de CLOSE
      DBMS_OUTPUT.PUT_LINE('  niciun angajat cu codul sub 110');
    END IF;
    CLOSE c_ang;
  END LOOP;
END;
/
-- #endregion
