-- #region solutie
CREATE OR REPLACE PACKAGE BODY dept_pkg_pnu AS
  e_copii EXCEPTION;                       -- privată, văzută în tot corpul
  PRAGMA EXCEPTION_INIT(e_copii, -2292);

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
    IF SQL%ROWCOUNT = 0 THEN
      RAISE_APPLICATION_ERROR(-20310, 'departamentul ' || p_id || ' nu exista');
    END IF;
  END upd_dept;

  PROCEDURE del_dept (p_id IN dep_pnu.department_id%TYPE) IS
  BEGIN
    DELETE FROM dep_pnu WHERE department_id = p_id;
    IF SQL%ROWCOUNT = 0 THEN
      RAISE_APPLICATION_ERROR(-20310, 'departamentul ' || p_id || ' nu exista');
    END IF;
  EXCEPTION
    WHEN e_copii THEN
      RAISE_APPLICATION_ERROR(-20311, 'departamentul ' || p_id || ' are angajati');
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
DECLARE
  v_id dep_pnu.department_id%TYPE;
BEGIN
  dept_pkg_pnu.add_dept('Cercetare');
  v_id := dep_seq_pnu.CURRVAL;
  DBMS_OUTPUT.PUT_LINE('adaugat: ' || dept_pkg_pnu.get_dept(v_id));
  dept_pkg_pnu.upd_dept(v_id, 'Dezvoltare');
  DBMS_OUTPUT.PUT_LINE('modificat: ' || dept_pkg_pnu.get_dept(v_id));
  dept_pkg_pnu.del_dept(v_id);
  DBMS_OUTPUT.PUT_LINE('sters: ' || NVL(dept_pkg_pnu.get_dept(v_id), 'nu mai exista'));
  BEGIN
    dept_pkg_pnu.del_dept(50);
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
  END;
  BEGIN
    dept_pkg_pnu.upd_dept(999, 'X');
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
  END;
  ROLLBACK;
END;
/
-- #endregion
