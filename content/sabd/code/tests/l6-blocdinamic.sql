-- Data curenta se inlocuieste cu un marcaj, ca iesirea sa fie aceeasi in orice zi.
SET SERVEROUTPUT OFF
EXECUTE DBMS_OUTPUT.ENABLE
@/w/code/l6-blocdinamic.sql
SET SERVEROUTPUT ON FORMAT WRAPPED
DECLARE
  v_l DBMS_OUTPUT.CHARARR; v_n INTEGER := 100;
BEGIN
  DBMS_OUTPUT.GET_LINES(v_l, v_n);
  FOR i IN 1..v_n LOOP
    DBMS_OUTPUT.PUT_LINE(REPLACE(REPLACE(v_l(i), TO_CHAR(SYSDATE, 'DD/MM/YYYY'), '<azi, DD/MM/YYYY>'), TO_CHAR(SYSDATE, 'YYYY-MM-DD'), '<azi, YYYY-MM-DD>'));
  END LOOP;
END;
/
