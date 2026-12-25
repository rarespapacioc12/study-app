-- #region solutie
CREATE OR REPLACE FUNCTION dep_test_pnu (p_id IN dep_pnu.department_id%TYPE)
  RETURN dep_pnu.department_name%TYPE IS
BEGIN
  RETURN dept_pkg_pnu.get_dept(p_id);
END;
/
SELECT object_name, object_type, status FROM user_objects
WHERE  object_name IN ('DEP_TEST_PNU', 'DEPT_PKG_PNU') ORDER BY 1, 2;
-- 1. recompilăm doar corpul
ALTER PACKAGE dept_pkg_pnu COMPILE BODY;
SELECT object_name, object_type, status FROM user_objects
WHERE  object_name IN ('DEP_TEST_PNU', 'DEPT_PKG_PNU') ORDER BY 1, 2;
-- 2. schimbăm specificația
CREATE OR REPLACE PACKAGE dept_pkg_pnu AS
  PROCEDURE add_dept (p_nume    IN dep_pnu.department_name%TYPE,
                      p_manager IN dep_pnu.manager_id%TYPE  DEFAULT NULL,
                      p_loc     IN dep_pnu.location_id%TYPE DEFAULT NULL);
  PROCEDURE upd_dept (p_id   IN dep_pnu.department_id%TYPE,
                      p_nume IN dep_pnu.department_name%TYPE);
  PROCEDURE del_dept (p_id IN dep_pnu.department_id%TYPE);
  FUNCTION  get_dept (p_id IN dep_pnu.department_id%TYPE)
    RETURN dep_pnu.department_name%TYPE;
  FUNCTION  nr_dept RETURN NUMBER;           -- nouă, neimplementată în corp
END dept_pkg_pnu;
/
SELECT object_name, object_type, status FROM user_objects
WHERE  object_name IN ('DEP_TEST_PNU', 'DEPT_PKG_PNU') ORDER BY 1, 2;
-- apelul eșuează cât timp corpul nu implementează nr_dept
SELECT dep_test_pnu(50) AS nume FROM dual;
-- #endregion
