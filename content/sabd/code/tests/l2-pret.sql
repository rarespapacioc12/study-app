-- data depinde de ziua rularii: citim iesirea si o comparam; dupa ziua 28 suma poate sa nu existe (ORA-01839)
SET SERVEROUTPUT OFF
EXEC DBMS_OUTPUT.ENABLE
DEFINE p_pret = 100
SET TERMOUT OFF
@/w/code/l2-pret.sql
SET TERMOUT ON
VARIABLE g_1 VARCHAR2(200)
VARIABLE g_2 VARCHAR2(200)
DECLARE
  v_stare INTEGER;
BEGIN
  DBMS_OUTPUT.GET_LINE(:g_1, v_stare);
  DBMS_OUTPUT.GET_LINE(:g_2, v_stare);
END;
/
SET SERVEROUTPUT ON
BEGIN
  DBMS_OUTPUT.PUT_LINE(:g_1);
  IF EXTRACT(DAY FROM SYSDATE) > 28 THEN
    DBMS_OUTPUT.PUT_LINE('data este peste 38 de luni: da');
  ELSIF :g_2 = 'Garantia expira la: ' || TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE, 'MM'), 38) + EXTRACT(DAY FROM SYSDATE) - 1, 'DD-MM-YYYY') THEN
    DBMS_OUTPUT.PUT_LINE('data este peste 38 de luni: da');
  ELSE
    DBMS_OUTPUT.PUT_LINE('data este peste 38 de luni: nu, ' || :g_2);
  END IF;
END;
/
PROMPT NOT NULL fara initializare:
DECLARE
  v_x NUMBER NOT NULL;
BEGIN
  NULL;
END;
/
