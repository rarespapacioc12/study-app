-- #region solutie
DECLARE
  v_n PLS_INTEGER := &p_n;
  CURSOR c_sal IS
    SELECT DISTINCT salary FROM employees ORDER BY salary DESC;
  CURSOR c_ang (p_sal employees.salary%TYPE) IS
    SELECT last_name FROM employees WHERE salary = p_sal ORDER BY employee_id;
  v_sal employees.salary%TYPE;
BEGIN
  OPEN c_sal;
  LOOP
    FETCH c_sal INTO v_sal;
    EXIT WHEN c_sal%NOTFOUND OR c_sal%ROWCOUNT > v_n;
    FOR a IN c_ang(v_sal) LOOP
      DBMS_OUTPUT.PUT_LINE(c_sal%ROWCOUNT || '. ' || a.last_name || ' ' || v_sal);
    END LOOP;
  END LOOP;
  CLOSE c_sal;
END;
/
-- aceeași cerință, într-o singură interogare
SELECT pozitie, last_name, salary
FROM   (SELECT employee_id, last_name, salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS pozitie
        FROM   employees)
WHERE  pozitie <= &p_n
ORDER  BY pozitie, employee_id;
-- #endregion
