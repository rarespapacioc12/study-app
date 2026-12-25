-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
@/w/code/curs-checkoption.sql
SELECT employee_id, salary, department_id FROM emp_pnu WHERE employee_id = 104;
PROMPT == fara WITH CHECK OPTION linia dispare din vizualizare
CREATE OR REPLACE VIEW viz_dep60_pnu AS SELECT employee_id, salary, department_id FROM emp_pnu WHERE department_id = 60;
SELECT COUNT(*) AS linii FROM viz_dep60_pnu;
UPDATE viz_dep60_pnu SET department_id = 50 WHERE employee_id = 104;
SELECT COUNT(*) AS linii FROM viz_dep60_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
