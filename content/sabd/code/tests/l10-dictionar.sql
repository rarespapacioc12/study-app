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
@/w/code/l10-depterori.sql
@/w/code/l10-cachedep.sql
@/w/code/l10-oras.sql
SPOOL /tmp/&_USER..txt
COLUMN object_name FORMAT A20
COLUMN procedure_name FORMAT A20
COLUMN overload FORMAT A8
COLUMN text FORMAT A100
@/w/code/l10-dictionar.sql
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
