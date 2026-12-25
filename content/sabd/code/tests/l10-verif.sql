-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-verif.sql
PROMPT Datele se schimba, tabloul nu:
UPDATE emp_pnu SET department_id = 50 WHERE employee_id = 104;
EXEC verif_pkg_pnu.verifica('IT_PROG', 50)
EXEC verif_pkg_pnu.reincarca
EXEC verif_pkg_pnu.verifica('IT_PROG', 50)
PROMPT Verificare din tabel, inainte de modificare:
ROLLBACK;
SELECT COUNT(*) AS combinatii FROM (SELECT DISTINCT job_id, department_id FROM emp_pnu);
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
