-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-cascada.sql
PROMPT Un cod de copil fara parinte la sfarsitul comenzii da ORA-02291:
CREATE TRIGGER tr_cascada_pnu BEFORE UPDATE OF department_id ON dep_pnu FOR EACH ROW
BEGIN
  UPDATE emp_pnu SET department_id = 999 WHERE department_id = :OLD.department_id;
END;
/
UPDATE dep_pnu SET department_id = 11 WHERE department_id = 10;
DROP TRIGGER tr_cascada_pnu;
PROMPT Starea finala:
COLUMN constraint_name FORMAT A20
SELECT constraint_name, deferrable, deferred, status FROM user_constraints WHERE constraint_name = 'FK_EMP_DEP_PNU';
SELECT (SELECT COUNT(*) FROM emp_pnu) AS ang, (SELECT COUNT(*) FROM dep_pnu) AS dep FROM dual;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
