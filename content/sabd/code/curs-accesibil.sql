-- Curs 7, slide 11: ACCESSIBLE BY. Eroarea de la ultimul apel este intentionata.
-- #region solutie
CREATE OR REPLACE PROCEDURE intern_pnu
  ACCESSIBLE BY (PROCEDURE public_pnu) IS
BEGIN
  DBMS_OUTPUT.PUT_LINE('subprogram intern');
END intern_pnu;
/
CREATE OR REPLACE PROCEDURE public_pnu IS
BEGIN
  intern_pnu;
END public_pnu;
/
EXECUTE public_pnu
EXECUTE intern_pnu
-- #endregion
