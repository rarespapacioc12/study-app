-- #region solutie
DECLARE
  e_fara_angajat EXCEPTION;  PRAGMA EXCEPTION_INIT(e_fara_angajat, -20401);
  e_fara_dep     EXCEPTION;  PRAGMA EXCEPTION_INIT(e_fara_dep, -20402);
  e_acelasi_dep  EXCEPTION;  PRAGMA EXCEPTION_INIT(e_acelasi_dep, -20403);
  e_manager      EXCEPTION;  PRAGMA EXCEPTION_INIT(e_manager, -20404);

  -- subprogram local: un subbloc cu handler pentru fiecare pereche
  PROCEDURE incearca (p_emp NUMBER, p_dep NUMBER) IS
  BEGIN
    DBMS_OUTPUT.PUT('(' || p_emp || ', ' || p_dep || '): ');
    muta_angajat_pnu(p_emp, p_dep);
    DBMS_OUTPUT.PUT_LINE('mutat');
  EXCEPTION
    WHEN e_fara_angajat THEN DBMS_OUTPUT.PUT_LINE('cod de angajat gresit');
    WHEN e_fara_dep     THEN DBMS_OUTPUT.PUT_LINE('departament necunoscut');
    WHEN e_acelasi_dep  THEN DBMS_OUTPUT.PUT_LINE('nimic de mutat');
    WHEN e_manager      THEN DBMS_OUTPUT.PUT_LINE('managerii nu se muta');
  END;
BEGIN
  incearca(999, 50);
  incearca(100, 999);
  incearca(101, 90);
  incearca(200, 50);
  incearca(141, 80);
END;
/
SELECT cod, mesaj FROM jurnal_erori_pnu WHERE unitate = 'MUTA_ANGAJAT_PNU' ORDER BY id;
ROLLBACK;
-- #endregion
