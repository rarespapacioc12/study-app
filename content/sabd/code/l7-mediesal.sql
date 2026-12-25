-- Lab 7, 2.6: valoare intoarsa prin parametru OUT
-- #region solutie
CREATE OR REPLACE PROCEDURE medie_sal_pnu (p_medie OUT NUMBER) IS
BEGIN
  SELECT AVG(salary) INTO p_medie FROM emp_pnu;
END medie_sal_pnu;
/
VARIABLE g_medie NUMBER
EXECUTE medie_sal_pnu(:g_medie)
PRINT g_medie
-- #endregion
