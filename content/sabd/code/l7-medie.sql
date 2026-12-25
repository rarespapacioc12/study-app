-- Lab 7, 1.4: functii locale supraincarcate
-- #region solutie
DECLARE
  FUNCTION medie(p_dep employees.department_id%TYPE) RETURN NUMBER IS
    v_medie NUMBER;
  BEGIN
    SELECT AVG(salary) INTO v_medie FROM employees WHERE department_id = p_dep;
    RETURN v_medie;
  END medie;

  FUNCTION medie(p_dep employees.department_id%TYPE,
                 p_job employees.job_id%TYPE) RETURN NUMBER IS
    v_medie NUMBER;
  BEGIN
    SELECT AVG(salary) INTO v_medie FROM employees WHERE department_id = p_dep AND job_id = p_job;
    RETURN v_medie;
  END medie;
BEGIN
  DBMS_OUTPUT.PUT_LINE('Media in dep. 80: ' || ROUND(medie(80), 2));
  DBMS_OUTPUT.PUT_LINE('Media SA_MAN in dep. 80: ' || ROUND(medie(80, 'SA_MAN'), 2));
END;
/
-- #endregion
PROMPT Doar numele parametrului difera: apelul prin nume merge
DECLARE
  PROCEDURE p(p_a NUMBER) IS BEGIN DBMS_OUTPUT.PUT_LINE('varianta p_a'); END;
  PROCEDURE p(p_b NUMBER) IS BEGIN DBMS_OUTPUT.PUT_LINE('varianta p_b'); END;
BEGIN
  p(p_a => 1);
  p(p_b => 1);
END;
/
PROMPT Acelasi caz, apel prin pozitie: eroare
DECLARE
  PROCEDURE p(p_a NUMBER) IS BEGIN NULL; END;
  PROCEDURE p(p_b NUMBER) IS BEGIN NULL; END;
BEGIN
  p(1);
END;
/
PROMPT Doar subtipul difera: eroare la apel
DECLARE
  PROCEDURE p(p_a NUMBER)  IS BEGIN NULL; END;
  PROCEDURE p(p_a INTEGER) IS BEGIN NULL; END;
BEGIN
  p(1);
END;
/
