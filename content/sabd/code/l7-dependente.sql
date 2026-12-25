-- Lab 7, 4.3: invalidare si recompilare
-- #region solutie
COLUMN object_name FORMAT A20
CREATE OR REPLACE FUNCTION helper_pnu (p_x NUMBER) RETURN NUMBER IS
BEGIN
  RETURN p_x * 2;
END helper_pnu;
/
CREATE OR REPLACE FUNCTION dependent_pnu (p_x NUMBER) RETURN NUMBER IS
BEGIN
  RETURN helper_pnu(p_x) + 1;
END dependent_pnu;
/
-- doua proceduri care refera emp_pnu, pentru pasul cu ALTER TABLE
CREATE OR REPLACE PROCEDURE maxim_pnu IS
  v_sal emp_pnu.salary%TYPE;
BEGIN
  SELECT MAX(salary) INTO v_sal FROM emp_pnu;
END maxim_pnu;
/
CREATE OR REPLACE PROCEDURE salariu_pnu (p_cod emp_pnu.employee_id%TYPE) IS
  v_sal emp_pnu.salary%TYPE;
BEGIN
  SELECT salary INTO v_sal FROM emp_pnu WHERE employee_id = p_cod;   -- p_cod necalificat
END salariu_pnu;
/
PROMPT 1. Starea initiala
SELECT object_name, status FROM user_objects WHERE object_name IN ('HELPER_PNU', 'DEPENDENT_PNU') ORDER BY object_name;

CREATE OR REPLACE FUNCTION helper_pnu (p_x NUMBER, p_y NUMBER) RETURN NUMBER IS
BEGIN
  RETURN p_x * p_y;
END helper_pnu;
/
PROMPT 2. Dupa schimbarea parametrilor lui helper_pnu
SELECT object_name, status FROM user_objects WHERE object_name IN ('HELPER_PNU', 'DEPENDENT_PNU') ORDER BY object_name;
ALTER FUNCTION dependent_pnu COMPILE;
SHOW ERRORS FUNCTION dependent_pnu

CREATE OR REPLACE FUNCTION dependent_pnu (p_x NUMBER) RETURN NUMBER IS
BEGIN
  RETURN helper_pnu(p_x, 2) + 1;
END dependent_pnu;
/
PROMPT 3. Dupa adaptare
SELECT dependent_pnu(5) AS rezultat FROM dual;

ALTER TABLE emp_pnu ADD (test_col NUMBER);
PROMPT 4. Dupa adaugarea unei coloane
SELECT object_name, status FROM user_objects WHERE object_name IN ('DEPENDENT_PNU', 'MAXIM_PNU', 'SALARIU_PNU') ORDER BY object_name;
EXECUTE salariu_pnu(100)
PROMPT 5. Dupa apelul lui salariu_pnu (recompilare automata)
SELECT object_name, status FROM user_objects WHERE object_name = 'SALARIU_PNU';
ALTER TABLE emp_pnu DROP COLUMN test_col;
-- #endregion
SELECT object_name, status FROM user_objects WHERE object_name IN ('MAXIM_PNU', 'SALARIU_PNU') ORDER BY object_name;
