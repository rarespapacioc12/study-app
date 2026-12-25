-- Lab 7, 1.2: de ce p_comision nu poate fi OUT
-- #region solutie
PROMPT Varianta din enunt: p_comision OUT
DECLARE
  v_nume employees.last_name%TYPE;
  v_com  employees.commission_pct%TYPE := 0.2;

  PROCEDURE rez(p_rezultat IN OUT employees.last_name%TYPE,
                p_comision OUT    employees.commission_pct%TYPE,
                p_cod      IN     employees.employee_id%TYPE DEFAULT NULL) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE('La intrare p_comision = ' || NVL(TO_CHAR(p_comision), 'NULL'));
    IF p_comision IS NOT NULL THEN                     -- niciodata adevarat
      SELECT last_name INTO p_rezultat FROM employees
      WHERE commission_pct = p_comision
      ORDER BY salary DESC, employee_id FETCH FIRST 1 ROW ONLY;
    ELSE
      SELECT last_name INTO p_rezultat FROM employees WHERE employee_id = p_cod;
    END IF;
  END rez;
BEGIN
  rez(v_nume, v_com);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('NO_DATA_FOUND: s-a cautat codul NULL');
END;
/
PROMPT Varianta corectata: p_comision IN OUT
DECLARE
  v_nume employees.last_name%TYPE;
  v_com  employees.commission_pct%TYPE := 0.2;

  PROCEDURE rez(p_rezultat IN OUT employees.last_name%TYPE,
                p_comision IN OUT employees.commission_pct%TYPE,
                p_cod      IN     employees.employee_id%TYPE DEFAULT NULL) IS
  BEGIN
    IF p_comision IS NOT NULL THEN
      SELECT last_name INTO p_rezultat FROM employees
      WHERE commission_pct = p_comision
      ORDER BY salary DESC, employee_id FETCH FIRST 1 ROW ONLY;
    ELSE
      SELECT last_name INTO p_rezultat FROM employees WHERE employee_id = p_cod;
    END IF;
  END rez;
BEGIN
  rez(v_nume, v_com);
  DBMS_OUTPUT.PUT_LINE('Comision 0.2: ' || v_nume);
  v_com := NULL;
  rez(v_nume, v_com, 100);
  DBMS_OUTPUT.PUT_LINE('Cod 100: ' || v_nume);
END;
/
-- #endregion
SELECT last_name, salary FROM employees WHERE commission_pct = 0.2 ORDER BY salary DESC FETCH FIRST 2 ROWS ONLY;
