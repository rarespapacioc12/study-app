-- Lab 7, tema 3: trei functii locale cu acelasi nume
-- #region solutie
DECLARE
  FUNCTION nr_sal(p_dep employees.department_id%TYPE) RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM employees WHERE department_id = p_dep;
    RETURN v_nr;
  END;

  FUNCTION nr_sal(p_dep employees.department_id%TYPE, p_an NUMBER) RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM employees
    WHERE  department_id = p_dep AND EXTRACT(YEAR FROM hire_date) = p_an;
    RETURN v_nr;
  END;

  FUNCTION nr_sal(p_dep employees.department_id%TYPE, p_an NUMBER,
                  p_grila job_grades_pnu.grade_level%TYPE) RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    SELECT COUNT(*) INTO v_nr
    FROM   employees e JOIN job_grades_pnu g ON e.salary BETWEEN g.lowest_sal AND g.highest_sal
    WHERE  e.department_id = p_dep AND EXTRACT(YEAR FROM e.hire_date) = p_an
    AND    g.grade_level = p_grila;
    RETURN v_nr;
  END;
BEGIN
  DBMS_OUTPUT.PUT_LINE('Dep. 80: ' || nr_sal(80));
  DBMS_OUTPUT.PUT_LINE('Dep. 80, anul 1997: ' || nr_sal(80, 1997));
  DBMS_OUTPUT.PUT_LINE('Dep. 80, anul 1997, grila D: ' || nr_sal(80, 1997, 'D'));
END;
/
-- #endregion
SELECT last_name, salary FROM employees WHERE department_id = 80 AND TO_CHAR(hire_date, 'YYYY') = '1997' ORDER BY salary DESC, last_name;
