SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
PROMPT == constrangerea, inainte de corectare
ALTER TABLE lucreaza_pnu ADD CONSTRAINT ck_lucreaza_date_pnu CHECK (end_date >= start_date);
@/w/code/l1-inconsistente.sql
PROMPT == dupa: linia corectata
SELECT * FROM lucreaza_pnu WHERE project_id = 4 AND employee_id = 162;
PROMPT == o linie gresita noua
INSERT INTO lucreaza_pnu VALUES (4, 101, DATE '2006-09-01', DATE '2006-08-01');
PROMPT == end_date NULL trece (conditia este UNKNOWN)
INSERT INTO lucreaza_pnu VALUES (4, 101, DATE '2006-09-01', NULL);
SELECT * FROM lucreaza_pnu WHERE end_date IS NULL ORDER BY employee_id;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
