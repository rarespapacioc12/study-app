@/w/code/l3-mediedep.sql
PROMPT cheie NULL:
DECLARE
  TYPE t_tab IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
  v_tab t_tab;
BEGIN
  FOR r IN (SELECT department_id, salary FROM employees WHERE employee_id = 178) LOOP
    v_tab(r.department_id) := r.salary;
  END LOOP;
END;
/
