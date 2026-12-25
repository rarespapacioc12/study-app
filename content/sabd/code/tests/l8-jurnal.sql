-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN mesaj FORMAT A50
COLUMN unitate FORMAT A20
SPOOL OFF
@/w/code/l8-stiva.sql
SPOOL /tmp/&_USER..txt
@/w/code/l8-jurnal.sql
PROMPT Fara pragma, ROLLBACK sterge si jurnalul:
DELETE FROM jurnal_erori_pnu;
COMMIT;
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (306, 'Test');
  err_p1_pnu;
EXCEPTION
  WHEN OTHERS THEN
    INSERT INTO jurnal_erori_pnu (unitate, cod) VALUES ('fara pragma', -1476);
    ROLLBACK;
END;
/
SELECT COUNT(*) AS jurnal FROM jurnal_erori_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
