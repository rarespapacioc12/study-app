@/w/code/l3-record.sql
PROMPT fara valoarea implicita a campului oras:
DECLARE
  TYPE t_ang IS RECORD (
    cod  employees.employee_id%TYPE,
    oras VARCHAR2(30) NOT NULL);
  v_ang t_ang;
BEGIN
  NULL;
END;
/
