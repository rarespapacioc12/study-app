-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-deptpkg.sql
SHOW ERRORS
EXEC dept_pkg_pnu.add_dept('Cercetare', p_loc => 1700)
SELECT * FROM dep_pnu WHERE department_id >= 400;
SELECT dept_pkg_pnu.get_dept(400) AS d400, NVL(dept_pkg_pnu.get_dept(999), 'NULL') AS d999 FROM dual;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
