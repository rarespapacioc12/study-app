-- Data curenta nu intra in iesire: se verifica doar formatul si valoarea.
SET SERVEROUTPUT OFF
EXECUTE DBMS_OUTPUT.ENABLE
@/w/code/l7-firstpnu.sql
SET SERVEROUTPUT ON FORMAT WRAPPED
DECLARE
  v_l DBMS_OUTPUT.CHARARR; v_n INTEGER := 100;
BEGIN
  DBMS_OUTPUT.GET_LINES(v_l, v_n);
  DBMS_OUTPUT.PUT_LINE('Linii: ' || v_n);
  DBMS_OUTPUT.PUT_LINE(v_l(1));
  DBMS_OUTPUT.PUT_LINE('Linia 2 este data de azi, cu ora: ' || CASE WHEN SUBSTR(v_l(2), 1, 22) = 'Azi: ' || TO_CHAR(SYSDATE, 'DD-MONTH-YYYY')
    AND REGEXP_LIKE(v_l(2), ' \d\d:\d\d:\d\d$') THEN 'da' ELSE 'nu' END);
  DBMS_OUTPUT.PUT_LINE('Linia 3 este data de ieri: ' || CASE WHEN v_l(3) = 'Ieri: ' || TO_CHAR(SYSDATE - 1, 'DD-MON-YYYY') THEN 'da' ELSE 'nu' END);
END;
/
