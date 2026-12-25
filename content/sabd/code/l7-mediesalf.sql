-- Lab 7, 3.6: functie in clauza WHERE
-- #region solutie
CREATE OR REPLACE FUNCTION medie_sal_f_pnu RETURN NUMBER IS
  v_medie NUMBER;
BEGIN
  SELECT AVG(salary) INTO v_medie FROM employees;
  RETURN v_medie;
END medie_sal_f_pnu;
/
SELECT last_name, job_id, salary
FROM   employees
WHERE  salary > medie_sal_f_pnu
ORDER  BY salary DESC, last_name;
-- Rescriere: subcererea scalara necorelata se evalueaza o singura data
SELECT COUNT(*) AS peste_medie
FROM   employees
WHERE  salary > (SELECT medie_sal_f_pnu FROM dual);
-- #endregion
PROMPT De cate ori se apeleaza functia
CREATE OR REPLACE FUNCTION medie_num_pnu RETURN NUMBER IS
  v_medie NUMBER;
BEGIN
  DBMS_APPLICATION_INFO.SET_CLIENT_INFO(NVL(TO_NUMBER(SYS_CONTEXT('USERENV', 'CLIENT_INFO')), 0) + 1);
  SELECT AVG(salary) INTO v_medie FROM employees;
  RETURN v_medie;
END;
/
DECLARE
  v_nr PLS_INTEGER;
BEGIN
  DBMS_APPLICATION_INFO.SET_CLIENT_INFO(0);
  SELECT COUNT(*) INTO v_nr FROM employees WHERE salary > medie_num_pnu;
  DBMS_OUTPUT.PUT_LINE('Direct: ' || v_nr || ' linii, ' || SYS_CONTEXT('USERENV', 'CLIENT_INFO') || ' apeluri');
  DBMS_APPLICATION_INFO.SET_CLIENT_INFO(0);
  SELECT COUNT(*) INTO v_nr FROM employees WHERE salary > (SELECT medie_num_pnu FROM dual);
  DBMS_OUTPUT.PUT_LINE('Subcerere scalara: ' || v_nr || ' linii, ' || SYS_CONTEXT('USERENV', 'CLIENT_INFO') || ' apeluri');
END;
/
