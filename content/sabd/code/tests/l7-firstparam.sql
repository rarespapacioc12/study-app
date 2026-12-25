CREATE OR REPLACE PROCEDURE first_pnu IS BEGIN NULL; END;
/
GRANT EXECUTE ON first_pnu TO PUBLIC;
CREATE OR REPLACE PROCEDURE first_pnu IS BEGIN NULL; END;
/
SELECT COUNT(*) AS privilegii_dupa_replace FROM user_tab_privs_made WHERE table_name = 'FIRST_PNU';
SET SERVEROUTPUT OFF
EXECUTE DBMS_OUTPUT.ENABLE
@/w/code/l7-firstparam.sql
SET SERVEROUTPUT ON FORMAT WRAPPED
DECLARE
  v_linie VARCHAR2(200); v_stare INTEGER;
BEGIN
  DBMS_OUTPUT.GET_LINE(v_linie, v_stare);
  DBMS_OUTPUT.PUT_LINE(REPLACE(v_linie, USER, '<utilizator>'));
END;
/
SELECT COUNT(*) AS privilegii_dupa_drop FROM user_tab_privs_made WHERE table_name = 'FIRST_PNU';
PROMPT Apel fara parametru: eroare intentionata
EXECUTE first_pnu
