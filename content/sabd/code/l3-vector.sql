-- #region solutie
DECLARE
  TYPE secventa IS VARRAY(5) OF VARCHAR2(10);
  v_sec secventa := secventa('alb', 'negru', 'rosu', 'verde');
BEGIN
  DBMS_OUTPUT.PUT_LINE('initial: COUNT ' || v_sec.COUNT || ', LIMIT ' || v_sec.LIMIT);
  v_sec(3) := 'rosu';        -- inlocuieste elementul 3 (aici cu aceeasi valoare)
  DBMS_OUTPUT.PUT_LINE('dupa atribuire: COUNT ' || v_sec.COUNT || ', LIMIT ' || v_sec.LIMIT);
  v_sec.EXTEND;              -- al cincilea element, NULL
  DBMS_OUTPUT.PUT_LINE('dupa EXTEND: COUNT ' || v_sec.COUNT || ', LIMIT ' || v_sec.LIMIT);
  v_sec(5) := 'albastru';
  BEGIN
    v_sec.EXTEND;            -- ar fi al saselea: peste LIMIT
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
  END;
  DBMS_OUTPUT.PUT_LINE('la final: COUNT ' || v_sec.COUNT || ', LIMIT ' || v_sec.LIMIT);
END;
/
-- #endregion
