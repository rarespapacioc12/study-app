-- #region solutie
CREATE OR REPLACE TYPE datetab_pnu AS TABLE OF DATE;
/
CREATE TABLE famous_dates_pnu (
  id    NUMBER,
  dates datetab_pnu)
  NESTED TABLE dates STORE AS famous_dates_nt_pnu;

DECLARE
  v_date   datetab_pnu := datetab_pnu();
  v_citite datetab_pnu;
  v_i      PLS_INTEGER;
BEGIN
  v_date.EXTEND(5);
  v_date(1) := DATE '1859-01-24';
  v_date(2) := DATE '1877-05-09';
  v_date(3) := DATE '1918-12-01';
  v_date(4) := DATE '1969-07-20';
  v_date(5) := DATE '1989-12-22';
  v_date.DELETE(2);                          -- rămâne o poziție lipsă
  DBMS_OUTPUT.PUT_LINE('Inainte de stocare: ' || v_date.COUNT || ' elemente');
  v_i := v_date.FIRST;
  WHILE v_i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT_LINE('  (' || v_i || ') ' || TO_CHAR(v_date(v_i), 'DD-MM-YYYY'));
    v_i := v_date.NEXT(v_i);
  END LOOP;
  INSERT INTO famous_dates_pnu VALUES (1, v_date);
  SELECT dates INTO v_citite FROM famous_dates_pnu WHERE id = 1;
  DBMS_OUTPUT.PUT_LINE('Dupa citire: ' || v_citite.COUNT || ' elemente');
  v_i := v_citite.FIRST;
  WHILE v_i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT_LINE('  (' || v_i || ') ' || TO_CHAR(v_citite(v_i), 'DD-MM-YYYY'));
    v_i := v_citite.NEXT(v_i);
  END LOOP;
END;
/
-- #endregion
