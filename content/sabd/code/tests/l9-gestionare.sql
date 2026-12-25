-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SET LONGCHUNKSIZE 150
COLUMN ddl FORMAT A150
COLUMN trigger_name FORMAT A15
COLUMN triggering_event FORMAT A20
COLUMN column_name FORMAT A15
COLUMN column_usage FORMAT A20
@/w/code/l9-gestionare.sql
SELECT COUNT(*) AS triggeri FROM user_triggers;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
