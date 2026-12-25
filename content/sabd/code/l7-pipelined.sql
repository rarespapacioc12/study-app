-- Lab 7, 5.3: functie tabel conducta
-- #region solutie
CREATE OR REPLACE TYPE ang_row_pnu AS OBJECT (cod NUMBER(6), nume VARCHAR2(25), salariu NUMBER(8,2));
/
CREATE OR REPLACE TYPE ang_tab_pnu AS TABLE OF ang_row_pnu;
/
CREATE OR REPLACE FUNCTION angajati_dep_pnu (p_dep IN emp_pnu.department_id%TYPE)
  RETURN ang_tab_pnu PIPELINED IS
BEGIN
  FOR r IN (SELECT employee_id, last_name, salary FROM emp_pnu
            WHERE department_id = p_dep ORDER BY employee_id) LOOP
    PIPE ROW (ang_row_pnu(r.employee_id, r.last_name, r.salary));   -- trimite linia imediat
  END LOOP;
  RETURN;                                                           -- fara valoare
END angajati_dep_pnu;
/
SHOW ERRORS
SELECT * FROM TABLE(angajati_dep_pnu(90));

SELECT d.department_name, a.nume, a.salariu
FROM   dep_pnu d CROSS JOIN TABLE(angajati_dep_pnu(d.department_id)) a
WHERE  d.department_id IN (20, 90)
ORDER  BY d.department_id, a.cod;
-- #endregion
