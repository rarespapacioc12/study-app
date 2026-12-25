-- #region solutie
-- sursa: noii angajați și salariile corectate
CREATE TABLE salarii_noi_pnu (cod NUMBER(6), nume VARCHAR2(25), salariu NUMBER(8,2));
INSERT INTO salarii_noi_pnu VALUES (104, 'Ernst',    6500);
INSERT INTO salarii_noi_pnu VALUES (107, 'Lorentz',  4500);
INSERT INTO salarii_noi_pnu VALUES (310, 'Dobre',    5200);

MERGE INTO emp_pnu e
USING salarii_noi_pnu s
ON    (e.employee_id = s.cod)
WHEN MATCHED THEN
  UPDATE SET e.salary = s.salariu
WHEN NOT MATCHED THEN
  INSERT (employee_id, last_name, email, hire_date, job_id, salary)
  VALUES (s.cod, s.nume, UPPER(s.nume), DATE '2006-01-15', 'IT_PROG', s.salariu);
-- #endregion
