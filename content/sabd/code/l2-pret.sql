-- #region solutie
DECLARE
  c_tva      CONSTANT NUMBER(4,2) := 0.19;
  SUBTYPE t_pret IS NUMBER(10,2);
  v_pret     t_pret := &p_pret;
  v_data     DATE DEFAULT SYSDATE;
  v_garantie INTERVAL YEAR TO MONTH := INTERVAL '3-2' YEAR TO MONTH;
BEGIN
  DBMS_OUTPUT.PUT_LINE('Pret cu TVA: ' || v_pret * (1 + c_tva));
  DBMS_OUTPUT.PUT_LINE('Garantia expira la: ' || TO_CHAR(v_data + v_garantie, 'DD-MM-YYYY'));
END;
/
-- #endregion
