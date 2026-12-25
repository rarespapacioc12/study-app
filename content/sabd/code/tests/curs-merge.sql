-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
@/w/code/curs-merge.sql
SELECT employee_id, last_name, salary FROM emp_pnu WHERE employee_id IN (104, 107, 310) ORDER BY 1;
PROMPT == rulat inca o data: nu mai insereaza
MERGE INTO emp_pnu e USING salarii_noi_pnu s ON (e.employee_id = s.cod) WHEN MATCHED THEN UPDATE SET e.salary = s.salariu
WHEN NOT MATCHED THEN INSERT (employee_id, last_name, email, hire_date, job_id, salary) VALUES (s.cod, s.nume, UPPER(s.nume), DATE '2006-01-15', 'IT_PROG', s.salariu);
SELECT COUNT(*) AS linii FROM emp_pnu;
PROMPT == doua linii sursa pentru acelasi angajat (textul erorii difera intre versiuni, deci aratam doar codul)
UPDATE emp_pnu SET salary = 6000 WHERE employee_id = 104;
INSERT INTO salarii_noi_pnu VALUES (104, 'Ernst', 7000);
BEGIN
  MERGE INTO emp_pnu e USING salarii_noi_pnu s ON (e.employee_id = s.cod) WHEN MATCHED THEN UPDATE SET e.salary = s.salariu;
EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('ORA' || SQLCODE);
END;
/
PROMPT == coloana din ON nu se poate actualiza
MERGE INTO emp_pnu e USING salarii_noi_pnu s ON (e.employee_id = s.cod) WHEN MATCHED THEN UPDATE SET e.employee_id = s.cod;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
