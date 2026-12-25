-- #region solutie
DECLARE
  CURSOR c (p_cod employees.employee_id%TYPE DEFAULT NULL) IS
    SELECT last_name, salary
    FROM   employees
    WHERE  employee_id = p_cod OR p_cod IS NULL
    ORDER  BY employee_id;
  TYPE t_nume    IS TABLE OF employees.last_name%TYPE;
  TYPE t_salarii IS TABLE OF employees.salary%TYPE;
  v_nume     c%ROWTYPE;
  v_lista    t_nume    := t_nume();
  v_salarii  t_salarii := t_salarii();
BEGIN
  -- 1. un singur angajat, într-o înregistrare
  OPEN c(100);
  LOOP
    FETCH c INTO v_nume;
    EXIT WHEN c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE('Angajatul 100: ' || v_nume.last_name || ', ' || v_nume.salary);
  END LOOP;
  CLOSE c;
  -- 2. toți angajații, direct în elementele colecțiilor
  OPEN c;
  LOOP
    v_lista.EXTEND;
    v_salarii.EXTEND;
    FETCH c INTO v_lista(v_lista.LAST), v_salarii(v_salarii.LAST);
    EXIT WHEN c%NOTFOUND;
  END LOOP;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('Dupa bucla: ' || v_lista.COUNT || ' elemente');
  v_lista.TRIM;                               -- elementul adăugat pentru ultimul FETCH
  v_salarii.TRIM;
  DBMS_OUTPUT.PUT_LINE('Dupa TRIM: ' || v_lista.COUNT || ' elemente, ultimul ' || v_lista(v_lista.LAST));
  -- 3. varianta scurtă
  OPEN c;
  FETCH c BULK COLLECT INTO v_lista, v_salarii;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('BULK COLLECT: ' || v_lista.COUNT || ' elemente, ultimul ' || v_lista(v_lista.LAST));
END;
/
-- #endregion
