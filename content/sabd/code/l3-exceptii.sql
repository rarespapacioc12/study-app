-- #region solutie
DECLARE
  TYPE numar IS TABLE OF INTEGER;
  alfa numar;
BEGIN
  BEGIN
    alfa(1) := 77;                          -- COLLECTION_IS_NULL
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('a) ' || SQLERRM);
  END;
  alfa := numar(15, 26, 37);
  alfa(1) := ASCII('X');
  alfa(2) := 10 * alfa(1);
  BEGIN
    alfa('P') := 77;                        -- VALUE_ERROR
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('b) ' || SQLERRM);
  END;
  BEGIN
    alfa(4) := 47;                          -- SUBSCRIPT_BEYOND_COUNT
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('c) ' || SQLERRM);
  END;
  BEGIN
    alfa(NULL) := 7;                        -- VALUE_ERROR
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('d) ' || SQLERRM);
  END;
  BEGIN
    alfa(0) := 7;                           -- SUBSCRIPT_OUTSIDE_LIMIT
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('e) ' || SQLERRM);
  END;
  alfa.DELETE(1);
  BEGIN
    IF alfa(1) = 1 THEN NULL; END IF;       -- NO_DATA_FOUND
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('f) ' || SQLERRM);
  END;
END;
/
-- #endregion
