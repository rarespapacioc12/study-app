-- Lab 6, 2.6: blocuri PL/SQL dinamice, parametru OUT, ALTER SESSION
-- #region solutie
DECLARE
  v_r VARCHAR2(50);
BEGIN
  EXECUTE IMMEDIATE 'BEGIN DBMS_OUTPUT.PUT_LINE(''Mesaj: '' || :m); END;' USING 'salut din blocul dinamic';

  EXECUTE IMMEDIATE 'BEGIN :r := UPPER(:i); END;' USING OUT v_r, IN 'oracle';
  DBMS_OUTPUT.PUT_LINE('Rezultat OUT: ' || v_r);

  -- apostrofurile din sir: dublate sau cu q'[...]'
  EXECUTE IMMEDIATE 'ALTER SESSION SET NLS_DATE_FORMAT = ''DD/MM/YYYY''';
  DBMS_OUTPUT.PUT_LINE('Azi: ' || SYSDATE);
  EXECUTE IMMEDIATE q'[ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD']';
  DBMS_OUTPUT.PUT_LINE('Azi: ' || SYSDATE);
END;
/
-- #endregion
