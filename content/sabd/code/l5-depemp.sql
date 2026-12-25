-- #region solutie
CREATE TABLE dep_emp_pnu (cod_dep NUMBER(4), cod_ang NUMBER(6));

DECLARE
  TYPE t_dep IS TABLE OF employees.department_id%TYPE;
  v_dep t_dep;
BEGIN
  SELECT DISTINCT department_id BULK COLLECT INTO v_dep
  FROM   employees
  WHERE  department_id IS NOT NULL
  ORDER  BY department_id;
  FORALL i IN 1..v_dep.COUNT
    INSERT INTO dep_emp_pnu
      SELECT department_id, employee_id FROM employees WHERE department_id = v_dep(i);
  FOR i IN 1..v_dep.COUNT LOOP
    DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_dep(i) || ': ' || SQL%BULK_ROWCOUNT(i) || ' angajati');
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Total: ' || SQL%ROWCOUNT);
END;
/
-- cine lipsește
SELECT employee_id, last_name, department_id
FROM   employees
WHERE  employee_id NOT IN (SELECT cod_ang FROM dep_emp_pnu);
-- #endregion
