-- #region solutie
-- BULK COLLECT: tot rezultatul intr-o operatie
DECLARE
  TYPE t_nume IS TABLE OF employees.last_name%TYPE;
  v_nume t_nume;
BEGIN
  SELECT last_name BULK COLLECT INTO v_nume
  FROM   employees WHERE department_id = 90 ORDER BY employee_id;
  DBMS_OUTPUT.PUT_LINE('BULK COLLECT: ' || v_nume.COUNT || ' nume');
END;
/
-- FORALL: aceeasi comanda DML pentru toate elementele
DECLARE
  TYPE t_cod IS TABLE OF emp_pnu.employee_id%TYPE;
  v_cod t_cod := t_cod(100, 101, 102);
BEGIN
  FORALL i IN 1..v_cod.COUNT
    UPDATE emp_pnu SET salary = salary + 1 WHERE employee_id = v_cod(i);
  DBMS_OUTPUT.PUT_LINE('FORALL: ' || SQL%ROWCOUNT || ' linii');
  ROLLBACK;
END;
/
-- colectie multinivel: colectie de colectii
DECLARE
  TYPE t_linie   IS TABLE OF NUMBER;
  TYPE t_matrice IS TABLE OF t_linie;
  v_m t_matrice := t_matrice(t_linie(1, 2), t_linie(3, 4, 5));
BEGIN
  DBMS_OUTPUT.PUT_LINE('multinivel: v_m(2)(3) = ' || v_m(2)(3));
END;
/
-- operatorul TABLE: tipul este creat in baza de date
SELECT SUM(COLUMN_VALUE) AS suma FROM TABLE(numtab_pnu(1, 2, 3));
-- #endregion
