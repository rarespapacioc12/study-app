-- #region solutie
-- „Pare să funcționeze”: spune că a arhivat, dar pierde un rând
DECLARE
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN (SELECT employee_id, last_name FROM emp_pnu WHERE department_id = 90) LOOP
    BEGIN
      INSERT INTO org_tab_pnu (cod_tab, text_tab)
      VALUES (CASE r.employee_id WHEN 102 THEN 101 ELSE r.employee_id END, r.last_name);
    EXCEPTION
      WHEN OTHERS THEN NULL;
    END;
    v_nr := v_nr + 1;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('arhivati: ' || v_nr);
END;
/
SELECT COUNT(*) AS in_arhiva FROM org_tab_pnu;
ROLLBACK;
-- Corectat: numărăm ce s-a inserat, prindem doar eroarea prevăzută, o arătăm cu context
DECLARE
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN (SELECT employee_id, last_name FROM emp_pnu WHERE department_id = 90 ORDER BY employee_id) LOOP
    BEGIN
      INSERT INTO org_tab_pnu (cod_tab, text_tab)
      VALUES (CASE r.employee_id WHEN 102 THEN 101 ELSE r.employee_id END, r.last_name);
      v_nr := v_nr + SQL%ROWCOUNT;
    EXCEPTION
      WHEN DUP_VAL_ON_INDEX THEN
        DBMS_OUTPUT.PUT_LINE('cod duplicat la angajatul ' || r.employee_id || ' ' || r.last_name);
    END;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('arhivati: ' || v_nr);
END;
/
SELECT COUNT(*) AS in_arhiva FROM org_tab_pnu;
ROLLBACK;
-- #endregion
