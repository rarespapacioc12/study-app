-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SPOOL OFF
@/w/code/l8-stiva.sql
@/w/code/l8-jurnal.sql
SPOOL /tmp/&_USER..txt
@/w/code/l8-mutarelimita.sql
SHOW ERRORS
PROMPT Departamentul 50 are 45 de angajati; mutam din 80, pe rand:
BEGIN
  FOR r IN (SELECT employee_id FROM emp_pnu WHERE department_id = 80 AND job_id = 'SA_REP' AND ROWNUM <= 5) LOOP
    muta_angajat_pnu(r.employee_id, 50);
  END LOOP;
END;
/
SELECT COUNT(*) AS in_50 FROM emp_pnu WHERE department_id = 50;
EXEC muta_angajat_pnu(178, 50)
SELECT COUNT(*) AS in_50 FROM emp_pnu WHERE department_id = 50;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
