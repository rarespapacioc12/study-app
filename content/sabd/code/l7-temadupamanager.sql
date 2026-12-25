-- Lab 7, tema 2: salariati angajati dupa toti subordonatii unui manager
-- #region solutie
CREATE OR REPLACE FUNCTION nr_dupa_manager_pnu (p_mgr IN employees.manager_id%TYPE) RETURN NUMBER IS
  v_nr PLS_INTEGER;
BEGIN
  SELECT COUNT(*) INTO v_nr
  FROM   employees
  WHERE  hire_date > (SELECT MAX(hire_date) FROM employees WHERE manager_id = p_mgr);
  RETURN v_nr;                                         -- 0 daca nu are subordonati
END nr_dupa_manager_pnu;
/
BEGIN
  DBMS_OUTPUT.PUT_LINE('Dupa subordonatii lui 100: ' || nr_dupa_manager_pnu(100));
END;
/
-- #endregion
SELECT nr_dupa_manager_pnu(103) AS mgr_103, nr_dupa_manager_pnu(107) AS fara_subordonati FROM dual;
SELECT COUNT(*) AS cu_all_100 FROM employees WHERE hire_date > ALL (SELECT hire_date FROM employees WHERE manager_id = 100);
SELECT COUNT(*) AS cu_all_107 FROM employees WHERE hire_date > ALL (SELECT hire_date FROM employees WHERE manager_id = 107);
