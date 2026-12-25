-- #region solutie
DECLARE
  TYPE t_zile IS TABLE OF VARCHAR2(12) INDEX BY PLS_INTEGER;
  v_zile t_zile := t_zile(1 => 'Luni', 2 => 'Marti', 3 => 'Miercuri');
BEGIN
  DBMS_OUTPUT.PUT_LINE(v_zile.COUNT || ' elemente, al doilea: ' || v_zile(2));
END;
/
-- #endregion
