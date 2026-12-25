-- #region solutie
DECLARE
  e1 EXCEPTION;
  e2 EXCEPTION;
BEGIN
  DBMS_OUTPUT.PUT_LINE('exterior: inainte de subbloc');
  BEGIN
    DBMS_OUTPUT.PUT_LINE('subbloc: inainte de RAISE');
    RAISE e2;
    DBMS_OUTPUT.PUT_LINE('subbloc: dupa RAISE');          -- nu se execută
  EXCEPTION
    WHEN e1 THEN DBMS_OUTPUT.PUT_LINE('subbloc: handler e1');
  END;
  DBMS_OUTPUT.PUT_LINE('exterior: dupa subbloc');         -- nu se execută
EXCEPTION
  WHEN e2 THEN DBMS_OUTPUT.PUT_LINE('exterior: handler e2');
END;
/
-- #endregion
