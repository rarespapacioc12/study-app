-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
@/w/code/l1-vizualizare.sql
SELECT cod_ang, nume, cod_dep, nume_dep FROM viz_emp_dep_pnu WHERE cod_ang = 303;
SELECT employee_id, last_name, department_id FROM emp_pnu WHERE employee_id = 303;
PROMPT == DELETE prin vizualizare sterge din emp_pnu
DELETE FROM viz_emp_dep_pnu WHERE cod_ang = 303;
SELECT (SELECT COUNT(*) FROM emp_pnu) AS angajati, (SELECT COUNT(*) FROM dep_pnu) AS departamente FROM dual;
PROMPT == daca vizualizarea ia codul din dep_pnu (d.department_id), nu se mai poate completa
CREATE OR REPLACE VIEW viz_gresit AS SELECT e.employee_id, e.last_name, d.department_id FROM emp_pnu e JOIN dep_pnu d ON d.department_id = e.department_id;
SELECT column_name, updatable FROM user_updatable_columns WHERE table_name = 'VIZ_GRESIT';
DROP VIEW viz_gresit;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
