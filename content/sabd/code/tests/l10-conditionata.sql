-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-conditionata.sql
PROMPT Doar schimbarea parametrului, fara recompilare, nu are efect:
ALTER SESSION SET PLSQL_CCFLAGS = 'debug:TRUE';
EXEC test_cc_pnu
PROMPT COMPILE REUSE SETTINGS pastreaza debug:FALSE:
ALTER PROCEDURE test_cc_pnu COMPILE REUSE SETTINGS;
EXEC test_cc_pnu
COLUMN plsql_ccflags FORMAT A20
SELECT plsql_ccflags FROM user_plsql_object_settings WHERE name = 'TEST_CC_PNU';
PROMPT COMPILE simplu ia valoarea sesiunii:
ALTER PROCEDURE test_cc_pnu COMPILE;
EXEC test_cc_pnu
ALTER SESSION SET PLSQL_CCFLAGS = '';
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
