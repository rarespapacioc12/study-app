-- #region solutie
-- Soluția 1: contor
DECLARE
  v_sel_cont PLS_INTEGER := 1;
  v_nume     emp_pnu.last_name%TYPE;
BEGIN
  SELECT last_name INTO v_nume
  FROM   emp_pnu
  WHERE  (department_id, salary) =
         (SELECT department_id, MAX(salary)
          FROM   emp_pnu
          GROUP BY department_id
          HAVING AVG(salary) = (SELECT MIN(AVG(salary)) FROM emp_pnu GROUP BY department_id));
  DBMS_OUTPUT.PUT_LINE('1: ' || v_nume);
  v_sel_cont := 2;
  SELECT last_name INTO v_nume
  FROM   (SELECT e.last_name, e.salary, MAX(e.salary) OVER () AS sal_max
          FROM   emp_pnu e
          JOIN   dep_pnu d ON d.department_id = e.department_id
          JOIN   loc_pnu l ON l.location_id = d.location_id
          WHERE  l.city = 'Oxford')
  WHERE  salary = sal_max;
  DBMS_OUTPUT.PUT_LINE('2: ' || v_nume);
  v_sel_cont := 3;
  SELECT last_name INTO v_nume
  FROM   emp_pnu
  WHERE  hire_date = (SELECT MAX(hire_date) FROM emp_pnu);
  DBMS_OUTPUT.PUT_LINE('3: ' || v_nume);
EXCEPTION
  WHEN TOO_MANY_ROWS THEN
    INSERT INTO mesaje_pnu VALUES ('contor: comanda SELECT ' || v_sel_cont || ' intoarce mai multe linii');
END;
/
-- Soluția 2: câte un subbloc pentru fiecare comandă
DECLARE
  v_nume emp_pnu.last_name%TYPE;
BEGIN
  BEGIN
    SELECT last_name INTO v_nume
    FROM   emp_pnu
    WHERE  (department_id, salary) =
           (SELECT department_id, MAX(salary)
            FROM   emp_pnu
            GROUP BY department_id
            HAVING AVG(salary) = (SELECT MIN(AVG(salary)) FROM emp_pnu GROUP BY department_id));
    DBMS_OUTPUT.PUT_LINE('1: ' || v_nume);
  EXCEPTION
    WHEN TOO_MANY_ROWS THEN INSERT INTO mesaje_pnu VALUES ('subbloc: SELECT 1, mai multe linii');
  END;
  BEGIN
    SELECT last_name INTO v_nume
    FROM   (SELECT e.last_name, e.salary, MAX(e.salary) OVER () AS sal_max
            FROM   emp_pnu e
            JOIN   dep_pnu d ON d.department_id = e.department_id
            JOIN   loc_pnu l ON l.location_id = d.location_id
            WHERE  l.city = 'Oxford')
    WHERE  salary = sal_max;
    DBMS_OUTPUT.PUT_LINE('2: ' || v_nume);
  EXCEPTION
    WHEN TOO_MANY_ROWS THEN INSERT INTO mesaje_pnu VALUES ('subbloc: SELECT 2, mai multe linii');
  END;
  BEGIN
    SELECT last_name INTO v_nume
    FROM   emp_pnu
    WHERE  hire_date = (SELECT MAX(hire_date) FROM emp_pnu);
    DBMS_OUTPUT.PUT_LINE('3: ' || v_nume);
  EXCEPTION
    WHEN TOO_MANY_ROWS THEN INSERT INTO mesaje_pnu VALUES ('subbloc: SELECT 3, mai multe linii');
  END;
END;
/
-- #endregion
