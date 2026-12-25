-- #region solutie
-- Excepție în secțiunea declarativă a subblocului
BEGIN
  DECLARE
    nr NUMBER(3) := 'XYZ';
  BEGIN
    DBMS_OUTPUT.PUT_LINE('subbloc: corp');
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('subbloc: OTHERS');
  END;
  DBMS_OUTPUT.PUT_LINE('exterior: dupa subbloc');
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('exterior: OTHERS, SQLCODE = ' || SQLCODE);
END;
/
-- Excepție ridicată într-un handler al subblocului
DECLARE
  e1 EXCEPTION;
  e2 EXCEPTION;
BEGIN
  BEGIN
    RAISE e1;
  EXCEPTION
    WHEN e1 THEN
      DBMS_OUTPUT.PUT_LINE('subbloc: handler e1');
      RAISE e2;
    WHEN e2 THEN
      DBMS_OUTPUT.PUT_LINE('subbloc: handler e2');
  END;
EXCEPTION
  WHEN e2 THEN DBMS_OUTPUT.PUT_LINE('exterior: handler e2');
END;
/
-- #endregion
