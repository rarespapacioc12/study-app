-- Sesiunea B: recompilează corpul pachetului
CREATE OR REPLACE PACKAGE BODY stare_pkg_pnu AS
  FUNCTION urmator RETURN PLS_INTEGER IS
  BEGIN
    g_contor := g_contor + 1;   -- schimbat de B
    RETURN g_contor;
  END urmator;
END stare_pkg_pnu;
/
EXIT
