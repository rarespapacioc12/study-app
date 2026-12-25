-- #region solutie
DECLARE
  TYPE t_nr IS TABLE OF NUMBER;
  v_stiva t_nr := t_nr();
  v_coada t_nr := t_nr();
BEGIN
  -- stiva: push = EXTEND + atribuire
  FOR i IN 1..5 LOOP
    v_stiva.EXTEND;
    v_stiva(v_stiva.LAST) := i;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('stiva, peek: ' || v_stiva(v_stiva.LAST));
  -- pop = citirea ultimului + TRIM
  DBMS_OUTPUT.PUT('stiva, pop: ');
  WHILE v_stiva.COUNT > 0 LOOP
    DBMS_OUTPUT.PUT(v_stiva(v_stiva.LAST) || ' ');
    v_stiva.TRIM;
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  -- coada: enqueue = EXTEND + atribuire
  FOR i IN 1..5 LOOP
    v_coada.EXTEND;
    v_coada(v_coada.LAST) := i;
  END LOOP;
  -- dequeue = citirea primului + DELETE(FIRST)
  DBMS_OUTPUT.PUT('coada, dequeue: ');
  WHILE v_coada.COUNT > 0 LOOP
    DBMS_OUTPUT.PUT(v_coada(v_coada.FIRST) || ' ');
    v_coada.DELETE(v_coada.FIRST);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
