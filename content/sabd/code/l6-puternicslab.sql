-- Lab 6, 1.2: cursor puternic fata de cursor slab. Erorile sunt intentionate.
-- #region solutie
PROMPT 1. Puternic, sir dinamic: eroare la compilare
DECLARE
  TYPE t_emp IS REF CURSOR RETURN emp_pnu%ROWTYPE;
  v_tare t_emp;
BEGIN
  OPEN v_tare FOR 'SELECT last_name FROM emp_pnu';
END;
/
PROMPT 2. Puternic, cerere statica de alt tip: eroare la compilare
DECLARE
  TYPE t_emp IS REF CURSOR RETURN emp_pnu%ROWTYPE;
  v_tare t_emp;
BEGIN
  OPEN v_tare FOR SELECT last_name FROM emp_pnu;
END;
/
PROMPT 3. Slab, sir dinamic: OPEN reuseste, FETCH esueaza la executie
DECLARE
  v_slab SYS_REFCURSOR;
  v_emp  emp_pnu%ROWTYPE;
BEGIN
  OPEN v_slab FOR 'SELECT last_name FROM emp_pnu';
  DBMS_OUTPUT.PUT_LINE('OPEN a reusit');
  FETCH v_slab INTO v_emp;
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE('FETCH: ORA' || SQLCODE);
    CLOSE v_slab;
END;
/
PROMPT 4. Slab, aceeasi cerere scrisa static
DECLARE
  v_slab SYS_REFCURSOR;
  v_emp  emp_pnu%ROWTYPE;
BEGIN
  OPEN v_slab FOR SELECT last_name FROM emp_pnu;
  DBMS_OUTPUT.PUT_LINE('OPEN a reusit');
  FETCH v_slab INTO v_emp;
EXCEPTION
  WHEN ROWTYPE_MISMATCH THEN
    DBMS_OUTPUT.PUT_LINE('FETCH: ROWTYPE_MISMATCH, ORA' || SQLCODE);
    CLOSE v_slab;
END;
/
-- #endregion
