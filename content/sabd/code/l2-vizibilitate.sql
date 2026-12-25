-- #region solutie
-- blocul din enunt fara linia gresita, cu afisari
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
    DBMS_OUTPUT.PUT_LINE('subbloc: v_cantitate = ' || v_cantitate);
    DBMS_OUTPUT.PUT_LINE('subbloc: v_locatie = ' || v_locatie);
    DBMS_OUTPUT.PUT_LINE('subbloc: bloc.v_cantitate = ' || bloc.v_cantitate);
  END;
  v_cantitate := v_cantitate + 1;
  v_mesaj     := v_mesaj || ' se afla in stoc';
  -- v_locatie nu exista aici: a fost declarata in subbloc
  DBMS_OUTPUT.PUT_LINE('bloc: v_cantitate = ' || v_cantitate);
  DBMS_OUTPUT.PUT_LINE('bloc: v_mesaj = ' || v_mesaj);
END bloc;
/
-- #endregion
