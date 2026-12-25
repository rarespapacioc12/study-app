-- ROWID-ul difera la fiecare rulare: citim iesirea si il inlocuim
SET SERVEROUTPUT OFF
EXEC DBMS_OUTPUT.ENABLE
@/w/code/l3-rowid.sql
VARIABLE g_l1 VARCHAR2(200)
VARIABLE g_l2 VARCHAR2(200)
VARIABLE g_l3 VARCHAR2(200)
DECLARE
  v_stare INTEGER;
BEGIN
  DBMS_OUTPUT.GET_LINE(:g_l1, v_stare);
  DBMS_OUTPUT.GET_LINE(:g_l2, v_stare);
  DBMS_OUTPUT.GET_LINE(:g_l3, v_stare);
END;
/
SET SERVEROUTPUT ON
BEGIN
  DBMS_OUTPUT.PUT_LINE(REGEXP_REPLACE(:g_l1, '[A-Za-z0-9+/]{18}$', '(18 caractere)'));
  DBMS_OUTPUT.PUT_LINE(:g_l2);
  DBMS_OUTPUT.PUT_LINE(:g_l3);
END;
/
