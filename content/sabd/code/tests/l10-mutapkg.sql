-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
SPOOL OFF
@/w/code/l10-cachedep.sql
@/w/code/l10-eroricentral.sql
SPOOL /tmp/&_USER..txt
SET FEEDBACK OFF
COLUMN object_name FORMAT A20
SPOOL OFF
@/w/code/l10-mutapkg.sql
SPOOL /tmp/&_USER..txt
@/w/code/l10-mutapkg.sql
PROMPT Dependentii lui emp_pkg_pnu si starea lor:
SELECT d.name, d.type, o.status FROM user_dependencies d JOIN user_objects o ON o.object_name = d.name AND o.object_type = d.type
WHERE d.referenced_name = 'EMP_PKG_PNU' AND d.name <> 'EMP_PKG_PNU';
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
