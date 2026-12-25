-- #region solutie
-- Sesiunea A
SELECT stare_pkg_pnu.urmator AS a1 FROM dual;
SELECT stare_pkg_pnu.urmator AS a2 FROM dual;
-- Sesiunea B, între timp, recompilează corpul:
--   CREATE OR REPLACE PACKAGE BODY stare_pkg_pnu AS ... END;
-- În test, pasul lui B este rulat cu HOST.
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l10-stare04068.b.inc > /dev/null
-- Sesiunea A, din nou
SELECT stare_pkg_pnu.urmator AS a3 FROM dual;
SELECT stare_pkg_pnu.urmator AS a4 FROM dual;
-- #endregion
