PROMPT blocul original:
<<bloc>>
DECLARE
  v_cantitate NUMBER(3)     := 300;
  v_mesaj     VARCHAR2(255) := 'Produs 1';
BEGIN
  <<subbloc>>
  DECLARE
    v_cantitate NUMBER(3)     := 1;
    v_mesaj     VARCHAR2(255) := 'Produs 2';
    v_locatie   VARCHAR2(50)  := 'Europa';
  BEGIN
    v_cantitate := v_cantitate + 1;
    v_locatie   := v_locatie || 'de est';
  END;
  v_cantitate := v_cantitate + 1;
  v_mesaj     := v_mesaj || ' se afla in stoc';
  v_locatie   := v_locatie || 'de est';
END bloc;
/
PROMPT blocul corectat:
@/w/code/l2-vizibilitate.sql
