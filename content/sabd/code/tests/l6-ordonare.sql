DEFINE p_col = 'last_name'
PROMPT &p_col
@/w/code/l6-ordonare.sql
DEFINE p_col = 'SALARY'
PROMPT &p_col
@/w/code/l6-ordonare.sql
DEFINE p_col = 'hire_date'
PROMPT &p_col
@/w/code/l6-ordonare.sql
DEFINE p_col = 'email'
PROMPT &p_col
@/w/code/l6-ordonare.sql
DEFINE p_col = '1; DROP TABLE emp_pnu'
PROMPT &p_col
@/w/code/l6-ordonare.sql
DEFINE p_col = ''
PROMPT gol
@/w/code/l6-ordonare.sql
PROMPT Cu variabila de legatura, valoarea este o constanta: ordinea nu este dupa salariu
DECLARE
  v_c SYS_REFCURSOR; v_min NUMBER; v_sal NUMBER;
BEGIN
  SELECT MIN(salary) INTO v_min FROM emp_pnu;
  OPEN v_c FOR 'SELECT salary FROM emp_pnu ORDER BY :c' USING 'SALARY';
  FETCH v_c INTO v_sal;
  CLOSE v_c;
  DBMS_OUTPUT.PUT_LINE('Prima linie are salariul minim: ' || CASE WHEN v_sal = v_min THEN 'da' ELSE 'nu' END);
END;
/
