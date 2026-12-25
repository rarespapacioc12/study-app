@/w/code/l3-exceptii.sql
PROMPT aceleasi erori, prinse dupa nume:
DECLARE
  TYPE numar IS TABLE OF INTEGER;
  alfa numar;
BEGIN
  FOR k IN 1..6 LOOP
    BEGIN
      IF k = 2 THEN alfa := numar(15, 26, 37); END IF;
      CASE k WHEN 1 THEN alfa(1) := 77;
             WHEN 2 THEN alfa('P') := 77;
             WHEN 3 THEN alfa(4) := 47;
             WHEN 4 THEN alfa(NULL) := 7;
             WHEN 5 THEN alfa(0) := 7;
             ELSE alfa.DELETE(1); IF alfa(1) = 1 THEN NULL; END IF;
      END CASE;
    EXCEPTION
      WHEN COLLECTION_IS_NULL      THEN DBMS_OUTPUT.PUT_LINE(k || ' COLLECTION_IS_NULL');
      WHEN VALUE_ERROR             THEN DBMS_OUTPUT.PUT_LINE(k || ' VALUE_ERROR');
      WHEN SUBSCRIPT_BEYOND_COUNT  THEN DBMS_OUTPUT.PUT_LINE(k || ' SUBSCRIPT_BEYOND_COUNT');
      WHEN SUBSCRIPT_OUTSIDE_LIMIT THEN DBMS_OUTPUT.PUT_LINE(k || ' SUBSCRIPT_OUTSIDE_LIMIT');
      WHEN NO_DATA_FOUND           THEN DBMS_OUTPUT.PUT_LINE(k || ' NO_DATA_FOUND');
    END;
  END LOOP;
END;
/
