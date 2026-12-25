-- Lab 7, 1.1: procedura locala care insereaza un departament
-- #region solutie
DECLARE
  v_dep dep_pnu%ROWTYPE;

  PROCEDURE adauga_dep(p_cod     IN dep_pnu.department_id%TYPE,
                       p_nume    IN dep_pnu.department_name%TYPE,
                       p_manager IN dep_pnu.manager_id%TYPE,
                       p_locatie IN dep_pnu.location_id%TYPE) IS
  BEGIN
    INSERT INTO dep_pnu (department_id, department_name, manager_id, location_id)
    VALUES (p_cod, p_nume, p_manager, p_locatie);
  END adauga_dep;
BEGIN
  adauga_dep(300, 'Cercetare', 100, 1700);
  SELECT * INTO v_dep FROM dep_pnu WHERE department_id = 300;
  DBMS_OUTPUT.PUT_LINE(v_dep.department_id || ' ' || v_dep.department_name || ' ' ||
                       v_dep.manager_id || ' ' || v_dep.location_id);
  ROLLBACK;
END;
/
-- #endregion
SELECT COUNT(*) AS dupa_rollback FROM dep_pnu WHERE department_id = 300;
