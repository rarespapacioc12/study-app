-- Lab 7, 2.1: procedura stocata fara parametri
-- #region solutie
CREATE OR REPLACE PROCEDURE first_pnu IS
  v_azi DATE := SYSDATE;
BEGIN
  DBMS_OUTPUT.PUT_LINE('Programare PL/SQL');
  DBMS_OUTPUT.PUT_LINE('Azi: ' || TO_CHAR(v_azi, 'DD-MONTH-YYYY HH24:MI:SS'));
  DBMS_OUTPUT.PUT_LINE('Ieri: ' || TO_CHAR(v_azi - 1, 'DD-MON-YYYY'));
END first_pnu;
/
EXECUTE first_pnu
-- #endregion
