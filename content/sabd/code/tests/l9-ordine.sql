-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN mesaj FORMAT A30
@/w/code/l9-ordine.sql
SELECT COUNT(*) AS in_ordine FROM ordine_pnu;
PROMPT Ordinea din enunt (DROP, apoi ROLLBACK) lasa randurile in tabel:
CREATE TRIGGER tr_ord1_pnu BEFORE UPDATE ON dep_pnu
BEGIN
  INSERT INTO ordine_pnu (mesaj) VALUES ('BEFORE STATEMENT');
END;
/
UPDATE dep_pnu SET department_name = department_name WHERE department_id = 10;
DROP TRIGGER tr_ord1_pnu;
ROLLBACK;
SELECT COUNT(*) AS in_ordine FROM ordine_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
