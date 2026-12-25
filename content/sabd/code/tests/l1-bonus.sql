-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
-- tabelul există deja în schema de pregătire
DROP TABLE bonus_pnu PURGE;
@/w/code/l1-bonus.sql
SELECT COUNT(*) AS linii, SUM(valoare) AS total FROM bonus_pnu;
PROMPT == cate un exemplu pentru fiecare prag
SELECT e.employee_id, e.salary, b.valoare FROM bonus_pnu b JOIN emp_pnu e ON e.employee_id = b.cod_ang
WHERE e.employee_id IN (121, 123, 128, 187) ORDER BY e.salary;
PROMPT == GENERATED ALWAYS: nu dam noi valoarea
INSERT INTO bonus_pnu (id_bonus, cod_ang, valoare) VALUES (1000, 100, 1);
PROMPT == cheia externa
INSERT INTO bonus_pnu (cod_ang, valoare) VALUES (999, 1);
PROMPT == un angajat cu bonus nu mai poate fi sters
DELETE FROM emp_pnu WHERE employee_id = 128;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
