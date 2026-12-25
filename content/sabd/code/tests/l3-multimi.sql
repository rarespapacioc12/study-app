@/w/code/l3-multimi.sql
PROMPT conteaza de cate ori apare fiecare element:
DECLARE
  TYPE NumTab IS TABLE OF NUMBER;
BEGIN
  IF NumTab(1, 2) = NumTab(1, 2, 2) THEN DBMS_OUTPUT.PUT_LINE('egale'); ELSE DBMS_OUTPUT.PUT_LINE('diferite'); END IF;
END;
/
