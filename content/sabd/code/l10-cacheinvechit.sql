-- #region solutie
INSERT INTO dep_pnu (department_id, department_name) VALUES (400, 'Nou');
BEGIN
  emp_pkg_pnu.add_emp('Ana', 'Pop', 'APOP', p_dept => 400);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('inainte de init_dept: ' || SQLERRM);
END;
/
BEGIN
  emp_pkg_pnu.init_dept;
  emp_pkg_pnu.add_emp('Ana', 'Pop', 'APOP', p_dept => 400);
  DBMS_OUTPUT.PUT_LINE('dupa init_dept: adaugat');
END;
/
ROLLBACK;
-- #endregion
