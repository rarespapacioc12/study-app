-- #region solutie
DECLARE
  TYPE t_ang IS RECORD (
    cod     employees.employee_id%TYPE,
    nume    employees.last_name%TYPE,
    salariu employees.salary%TYPE := 0,
    oras    VARCHAR2(30) NOT NULL := 'Sibiu');
  v_ang t_ang;
BEGIN
  DBMS_OUTPUT.PUT_LINE('inainte: ' || v_ang.salariu || ', ' || v_ang.oras);
  SELECT e.employee_id, e.last_name, e.salary, l.city
  INTO   v_ang
  FROM   employees e
         JOIN departments d ON d.department_id = e.department_id
         JOIN locations l   ON l.location_id = d.location_id
  WHERE  e.employee_id = 100;
  DBMS_OUTPUT.PUT_LINE('dupa: ' || v_ang.cod || ' ' || v_ang.nume || ' '
                       || v_ang.salariu || ' ' || v_ang.oras);
END;
/
-- #endregion
