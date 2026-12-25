-- Curs 7, slide 5: ce vede si ce lasa in urma fiecare mod de transmitere
-- #region solutie
DECLARE
  v_in    NUMBER := 1;
  v_out   NUMBER := 2;
  v_inout NUMBER := 3;

  PROCEDURE p(p_in IN NUMBER, p_out OUT NUMBER, p_inout IN OUT NUMBER, p_esec IN BOOLEAN DEFAULT FALSE) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE('  la intrare: ' || p_in || ', ' || NVL(TO_CHAR(p_out), 'NULL') || ', ' || p_inout);
    p_out   := 20;
    p_inout := p_inout * 10;
    IF p_esec THEN
      RAISE VALUE_ERROR;
    END IF;
  END;

  PROCEDURE arata(p_text VARCHAR2) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_text || v_in || ', ' || v_out || ', ' || v_inout);
  END;
BEGIN
  arata('Inainte: ');
  BEGIN
    p(v_in, v_out, v_inout, p_esec => TRUE);
  EXCEPTION
    WHEN VALUE_ERROR THEN arata('Dupa exceptie: ');
  END;
  p(v_in, v_out, v_inout);
  arata('Dupa incheiere normala: ');
END;
/
-- #endregion
