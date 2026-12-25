-- #region solutie
DECLARE
  e_bulk EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_bulk, -24381);
  TYPE t_nr   IS TABLE OF NUMBER;
  TYPE t_text IS TABLE OF mesaje_pnu.rezultate%TYPE;
  v_id    t_nr := t_nr(100, 101, 102);
  v_sal   t_nr := t_nr(25000, -1, 18000);
  v_mesaj t_text := t_text();
BEGIN
  BEGIN
    FORALL i IN 1..v_id.COUNT SAVE EXCEPTIONS
      UPDATE emp_pnu SET salary = v_sal(i) WHERE employee_id = v_id(i);
  EXCEPTION
    WHEN e_bulk THEN
      -- întâi copiem erorile: următoarea comandă SQL schimbă atributele SQL%
      FOR j IN 1..SQL%BULK_EXCEPTIONS.COUNT LOOP
        v_mesaj.EXTEND;
        v_mesaj(j) := 'Angajatul ' || v_id(SQL%BULK_EXCEPTIONS(j).ERROR_INDEX) || ', salariul ' ||
          v_sal(SQL%BULK_EXCEPTIONS(j).ERROR_INDEX) || ': ' || SQLERRM(-SQL%BULK_EXCEPTIONS(j).ERROR_CODE);
        v_id.DELETE(SQL%BULK_EXCEPTIONS(j).ERROR_INDEX);      -- rămân doar liniile valide
      END LOOP;
      ROLLBACK;                                               -- anulăm prima încercare
      FORALL j IN 1..v_mesaj.COUNT
        INSERT INTO mesaje_pnu VALUES (v_mesaj(j));
      FORALL i IN INDICES OF v_id
        UPDATE emp_pnu SET salary = v_sal(i) WHERE employee_id = v_id(i);
      DBMS_OUTPUT.PUT_LINE('A doua incercare: ' || SQL%ROWCOUNT || ' linii');
  END;
END;
/
SELECT rezultate FROM mesaje_pnu;
SELECT employee_id, salary FROM emp_pnu WHERE employee_id IN (100, 101, 102) ORDER BY employee_id;
-- #endregion
