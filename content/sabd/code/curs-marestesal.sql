-- Curs 7, slide-urile 4 si 6: procedura cu DEFAULT si apelurile ei
-- #region solutie
CREATE OR REPLACE PROCEDURE mareste_sal_pnu (p_dep IN emp_pnu.department_id%TYPE,
                                             p_pct IN NUMBER DEFAULT 10) IS
BEGIN
  UPDATE emp_pnu SET salary = salary * (1 + p_pct / 100) WHERE department_id = p_dep;
  IF SQL%NOTFOUND THEN
    RAISE_APPLICATION_ERROR(-20010, 'Departament fara angajati: ' || p_dep);
  END IF;
END mareste_sal_pnu;
/
DECLARE
  PROCEDURE arata(p_cod emp_pnu.employee_id%TYPE) IS
    v_sal emp_pnu.salary%TYPE;
  BEGIN
    SELECT salary INTO v_sal FROM emp_pnu WHERE employee_id = p_cod;
    DBMS_OUTPUT.PUT_LINE('Salariul lui ' || p_cod || ': ' || v_sal);
  END;
BEGIN
  arata(145);
  mareste_sal_pnu(80);                          -- pozitie, 10% implicit
  arata(145);
  arata(120);
  mareste_sal_pnu(p_pct => 5, p_dep => 50);     -- nume, orice ordine
  arata(120);
  arata(100);
  mareste_sal_pnu(90, p_pct => 3);              -- mixt: intai pozitional
  arata(100);
  ROLLBACK;
  mareste_sal_pnu(120);                         -- departament fara angajati
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
-- #endregion
