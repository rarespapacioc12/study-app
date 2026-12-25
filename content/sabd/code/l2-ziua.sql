-- #region solutie
DECLARE
  v_abr VARCHAR2(10) := UPPER('&p_zi');
  v_zi  VARCHAR2(30);
BEGIN
  v_zi := CASE v_abr
            WHEN 'L'  THEN 'Luni'
            WHEN 'MA' THEN 'Marti'
            WHEN 'MI' THEN 'Miercuri'
            WHEN 'J'  THEN 'Joi'
            WHEN 'V'  THEN 'Vineri'
            WHEN 'S'  THEN 'Sambata'
            WHEN 'D'  THEN 'Duminica'
            ELSE 'abreviere necunoscuta'
          END;
  DBMS_OUTPUT.PUT_LINE('&p_zi: ' || v_zi);
END;
/
-- #endregion
