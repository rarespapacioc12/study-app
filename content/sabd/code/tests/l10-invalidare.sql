-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
SPOOL OFF
@/w/code/l10-deptpkg.sql
SPOOL /tmp/&_USER..txt
COLUMN object_name FORMAT A20
@/w/code/l10-invalidare.sql
SHOW ERRORS PACKAGE BODY dept_pkg_pnu
PROMPT Functia noua pusa prima in specificatie:
CREATE OR REPLACE PACKAGE dept_pkg_pnu AS
  FUNCTION  nr_dept RETURN NUMBER;
  PROCEDURE add_dept (p_nume    IN dep_pnu.department_name%TYPE,
                      p_manager IN dep_pnu.manager_id%TYPE  DEFAULT NULL,
                      p_loc     IN dep_pnu.location_id%TYPE DEFAULT NULL);
  PROCEDURE upd_dept (p_id IN dep_pnu.department_id%TYPE, p_nume IN dep_pnu.department_name%TYPE);
  PROCEDURE del_dept (p_id IN dep_pnu.department_id%TYPE);
  FUNCTION  get_dept (p_id IN dep_pnu.department_id%TYPE) RETURN dep_pnu.department_name%TYPE;
END dept_pkg_pnu;
/
SELECT object_name, object_type, status FROM user_objects WHERE object_name IN ('DEP_TEST_PNU', 'DEPT_PKG_PNU') ORDER BY 1, 2;
PROMPT Refacere: specificatia si corpul vechi, apoi functia
@/w/code/l10-deptpkg.sql
ALTER FUNCTION dep_test_pnu COMPILE;
SELECT object_name, object_type, status FROM user_objects WHERE object_name IN ('DEP_TEST_PNU', 'DEPT_PKG_PNU') ORDER BY 1, 2;
SELECT dep_test_pnu(50) AS nume FROM dual;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
