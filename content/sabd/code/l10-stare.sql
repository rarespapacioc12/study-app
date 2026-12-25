-- #region solutie
CREATE OR REPLACE PACKAGE stare_pkg_pnu AS
  g_contor PLS_INTEGER := 0;               -- publică: oricine o poate modifica
  FUNCTION urmator RETURN PLS_INTEGER;
END stare_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY stare_pkg_pnu AS
  FUNCTION urmator RETURN PLS_INTEGER IS
  BEGIN
    g_contor := g_contor + 1;
    RETURN g_contor;
  END urmator;
END stare_pkg_pnu;
/
SELECT stare_pkg_pnu.urmator AS apel1 FROM dual;
SELECT stare_pkg_pnu.urmator AS apel2 FROM dual;
SELECT stare_pkg_pnu.urmator AS apel3 FROM dual;
BEGIN
  stare_pkg_pnu.g_contor := 100;           -- ocolește funcția
END;
/
SELECT stare_pkg_pnu.urmator AS dupa_modificare FROM dual;
EXEC DBMS_SESSION.RESET_PACKAGE
SELECT stare_pkg_pnu.urmator AS dupa_reset FROM dual;
-- #endregion
