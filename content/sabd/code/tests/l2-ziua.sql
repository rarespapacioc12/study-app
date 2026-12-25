DEFINE p_zi = L
@/w/code/l2-ziua.sql
DEFINE p_zi = ma
@/w/code/l2-ziua.sql
DEFINE p_zi = Mi
@/w/code/l2-ziua.sql
DEFINE p_zi = d
@/w/code/l2-ziua.sql
DEFINE p_zi = X
@/w/code/l2-ziua.sql
PROMPT fara ELSE, expresia CASE da NULL:
DECLARE
  v_zi VARCHAR2(20);
BEGIN
  v_zi := CASE 'X' WHEN 'L' THEN 'Luni' END;
  IF v_zi IS NULL THEN DBMS_OUTPUT.PUT_LINE('NULL'); END IF;
END;
/
PROMPT fara ELSE, instructiunea CASE da eroare:
BEGIN
  CASE 'X' WHEN 'L' THEN DBMS_OUTPUT.PUT_LINE('Luni'); END CASE;
END;
/
