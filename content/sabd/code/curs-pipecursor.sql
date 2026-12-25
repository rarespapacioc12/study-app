-- Curs 7, slide 15: functie tabel conducta cu argument REF CURSOR
-- #region solutie
CREATE OR REPLACE TYPE linie_pnu AS OBJECT (nume VARCHAR2(25), anual NUMBER);
/
CREATE OR REPLACE TYPE linii_pnu AS TABLE OF linie_pnu;
/
CREATE OR REPLACE FUNCTION anual_pnu (p_c SYS_REFCURSOR) RETURN linii_pnu PIPELINED IS
  v_nume employees.last_name%TYPE;
  v_sal  employees.salary%TYPE;
BEGIN
  LOOP
    FETCH p_c INTO v_nume, v_sal;
    EXIT WHEN p_c%NOTFOUND;
    PIPE ROW (linie_pnu(v_nume, v_sal * 12));
  END LOOP;
  CLOSE p_c;
  RETURN;
END anual_pnu;
/
SELECT nume, anual
FROM   TABLE(anual_pnu(CURSOR(SELECT last_name, salary FROM employees WHERE department_id = 90)))
ORDER  BY anual DESC, nume;

-- functia nu poate fi tinta unui LMD, dar poate alimenta un INSERT ... SELECT
CREATE TABLE anuale_pnu (nume VARCHAR2(25), anual NUMBER);
INSERT INTO anuale_pnu
  SELECT nume, anual FROM TABLE(anual_pnu(CURSOR(SELECT last_name, salary FROM employees WHERE department_id = 60)));
SELECT COUNT(*) AS inserate FROM anuale_pnu;
-- #endregion
