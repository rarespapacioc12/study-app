-- Sesiunea B: are propriul contor
SET SERVEROUTPUT ON FEEDBACK OFF
EXEC DBMS_OUTPUT.PUT_LINE('sesiunea B: ' || verif_pkg_pnu.nr_apeluri)
EXIT
