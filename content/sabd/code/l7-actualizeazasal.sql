-- Lab 7, 2.7: parametru IN OUT
-- #region solutie
CREATE OR REPLACE PROCEDURE actualizeaza_sal_pnu (p_sal IN OUT NUMBER) IS
BEGIN
  p_sal := CASE
             WHEN p_sal IS NULL  THEN 1000             -- NULL se verifica explicit
             WHEN p_sal < 3000   THEN p_sal * 1.20
             WHEN p_sal <= 7000  THEN p_sal * 1.15
             ELSE p_sal * 1.10
           END;
END actualizeaza_sal_pnu;
/
VARIABLE g_sal NUMBER
BEGIN
  :g_sal := &p_sal;
  actualizeaza_sal_pnu(:g_sal);
END;
/
PRINT g_sal
-- #endregion
