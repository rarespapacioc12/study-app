-- #region solutie
DECLARE
  e_dep_inexistent EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_dep_inexistent, -20101);
  e_copii EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_copii, -2292);
BEGIN
  -- (a) în subbloc, ca să putem continua cu (b)
  BEGIN
    DELETE FROM emp_pnu e
    WHERE  e.department_id IS NOT NULL
    AND    NOT EXISTS (SELECT 1 FROM dep_pnu d WHERE d.department_id = e.department_id);
    IF SQL%ROWCOUNT = 0 THEN
      RAISE_APPLICATION_ERROR(-20101, 'nici un angajat nu lucreaza in departament inexistent');
    END IF;
  EXCEPTION
    WHEN e_dep_inexistent THEN DBMS_OUTPUT.PUT_LINE('(a) ' || SQLERRM);
  END;
  -- (b) comision mai mare decât jumătate din diferența față de șef
  DELETE FROM emp_pnu e
  WHERE  e.salary * e.commission_pct >
         (SELECT (s.salary - e.salary) / 2 FROM emp_pnu s WHERE s.employee_id = e.manager_id);
  DBMS_OUTPUT.PUT_LINE('(b) stersi: ' || SQL%ROWCOUNT);
EXCEPTION
  WHEN e_copii THEN
    RAISE_APPLICATION_ERROR(-20102, 'un angajat de sters este referit de alte tabele sau de subalterni');
END;
/
ROLLBACK;
-- #endregion
