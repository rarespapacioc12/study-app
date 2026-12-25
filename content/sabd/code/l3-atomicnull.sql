-- #region solutie
DECLARE
  TYPE alfa IS TABLE OF VARCHAR2(50);
  tab1 alfa;            -- colectie atomic NULL
  tab2 alfa := alfa();  -- colectie vida, dar initializata
BEGIN
  IF tab1 IS NULL THEN DBMS_OUTPUT.PUT_LINE('tab1 este NULL');
  ELSE DBMS_OUTPUT.PUT_LINE('tab1 este NOT NULL'); END IF;
  IF tab2 IS NULL THEN DBMS_OUTPUT.PUT_LINE('tab2 este NULL');
  ELSE DBMS_OUTPUT.PUT_LINE('tab2 este NOT NULL'); END IF;
  DBMS_OUTPUT.PUT_LINE('tab2.COUNT = ' || tab2.COUNT);
  BEGIN
    DBMS_OUTPUT.PUT_LINE(tab1.COUNT);
  EXCEPTION
    WHEN COLLECTION_IS_NULL THEN DBMS_OUTPUT.PUT_LINE('tab1.COUNT: ' || SQLERRM);
  END;
END;
/
-- #endregion
