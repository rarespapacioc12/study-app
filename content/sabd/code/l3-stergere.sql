-- #region solutie
DECLARE
  TYPE t_ang IS RECORD (
    cod     emp_pnu.employee_id%TYPE,
    nume    emp_pnu.last_name%TYPE,
    salariu emp_pnu.salary%TYPE,
    dep     emp_pnu.department_id%TYPE);
  v_ang t_ang;
BEGIN
  DELETE FROM emp_pnu
  WHERE  employee_id = &p_cod
  RETURNING employee_id, last_name, salary, department_id INTO v_ang;
  DBMS_OUTPUT.PUT_LINE('Sters: ' || v_ang.cod || ' ' || v_ang.nume || ' '
                       || v_ang.salariu || ' ' || v_ang.dep);
  ROLLBACK;
END;
/
-- ce chei externe trimit la emp_pnu
SELECT table_name, constraint_name
FROM   user_constraints
WHERE  constraint_type = 'R'
AND    r_constraint_name = 'PK_EMP_PNU'
ORDER  BY table_name;
-- #endregion
