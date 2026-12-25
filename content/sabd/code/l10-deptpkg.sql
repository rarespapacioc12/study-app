-- #region solutie
CREATE OR REPLACE PACKAGE dept_pkg_pnu AS
  PROCEDURE add_dept (p_nume    IN dep_pnu.department_name%TYPE,
                      p_manager IN dep_pnu.manager_id%TYPE  DEFAULT NULL,
                      p_loc     IN dep_pnu.location_id%TYPE DEFAULT NULL);
  PROCEDURE upd_dept (p_id   IN dep_pnu.department_id%TYPE,
                      p_nume IN dep_pnu.department_name%TYPE);
  PROCEDURE del_dept (p_id IN dep_pnu.department_id%TYPE);
  FUNCTION  get_dept (p_id IN dep_pnu.department_id%TYPE)
    RETURN dep_pnu.department_name%TYPE;
END dept_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY dept_pkg_pnu AS
  PROCEDURE add_dept (p_nume    IN dep_pnu.department_name%TYPE,
                      p_manager IN dep_pnu.manager_id%TYPE  DEFAULT NULL,
                      p_loc     IN dep_pnu.location_id%TYPE DEFAULT NULL) IS
  BEGIN
    INSERT INTO dep_pnu (department_id, department_name, manager_id, location_id)
    VALUES (dep_seq_pnu.NEXTVAL, p_nume, p_manager, p_loc);
  END add_dept;

  PROCEDURE upd_dept (p_id   IN dep_pnu.department_id%TYPE,
                      p_nume IN dep_pnu.department_name%TYPE) IS
  BEGIN
    UPDATE dep_pnu SET department_name = p_nume WHERE department_id = p_id;
  END upd_dept;

  PROCEDURE del_dept (p_id IN dep_pnu.department_id%TYPE) IS
  BEGIN
    DELETE FROM dep_pnu WHERE department_id = p_id;
  END del_dept;

  FUNCTION get_dept (p_id IN dep_pnu.department_id%TYPE)
    RETURN dep_pnu.department_name%TYPE IS
    v_nume dep_pnu.department_name%TYPE;
  BEGIN
    SELECT department_name INTO v_nume FROM dep_pnu WHERE department_id = p_id;
    RETURN v_nume;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN RETURN NULL;
  END get_dept;
END dept_pkg_pnu;
/
-- #endregion
