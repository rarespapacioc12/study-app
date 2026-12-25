-- Lab 7, 2.8: doi parametri OUT, cod inexistent
-- #region solutie
-- Varianta 1: fara handler
CREATE OR REPLACE PROCEDURE get_emp_pnu (p_cod   IN  emp_pnu.employee_id%TYPE,
                                         p_sal   OUT emp_pnu.salary%TYPE,
                                         p_titlu OUT jobs_pnu.job_title%TYPE) IS
BEGIN
  SELECT e.salary, j.job_title INTO p_sal, p_titlu
  FROM   emp_pnu e JOIN jobs_pnu j ON j.job_id = e.job_id
  WHERE  e.employee_id = p_cod;
END get_emp_pnu;
/
VARIABLE g_sal NUMBER
VARIABLE g_titlu VARCHAR2(35)
EXECUTE get_emp_pnu(100, :g_sal, :g_titlu)
PRINT g_sal g_titlu
BEGIN
  get_emp_pnu(999, :g_sal, :g_titlu);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Fara handler: ' || SQLERRM);
END;
/
-- Varianta 2: mesaj propriu
CREATE OR REPLACE PROCEDURE get_emp_pnu (p_cod   IN  emp_pnu.employee_id%TYPE,
                                         p_sal   OUT emp_pnu.salary%TYPE,
                                         p_titlu OUT jobs_pnu.job_title%TYPE) IS
BEGIN
  SELECT e.salary, j.job_title INTO p_sal, p_titlu
  FROM   emp_pnu e JOIN jobs_pnu j ON j.job_id = e.job_id
  WHERE  e.employee_id = p_cod;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20300, 'Angajatul ' || p_cod || ' nu exista');
END get_emp_pnu;
/
EXECUTE get_emp_pnu(145, :g_sal, :g_titlu)
PRINT g_sal g_titlu
BEGIN
  get_emp_pnu(999, :g_sal, :g_titlu);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Cu handler: ' || SQLERRM);
END;
/
-- #endregion
