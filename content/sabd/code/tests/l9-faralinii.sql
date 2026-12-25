-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
UPDATE program_pnu SET zile_permise = 'NONE';
COMMIT;
@/w/code/l9-program.sql
SET FEEDBACK ON
@/w/code/l9-faralinii.sql
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
