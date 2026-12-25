-- #region solutie
CREATE OR REPLACE TRIGGER tr_program_pnu
  BEFORE INSERT OR UPDATE OR DELETE ON emp_pnu
DECLARE
  e_in_afara EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_in_afara, -20810);
BEGIN
  verifica_program_pnu;
EXCEPTION
  WHEN e_in_afara THEN
    IF INSERTING THEN
      RAISE_APPLICATION_ERROR(-20811, 'inserarea este permisa doar in timpul programului');
    ELSIF UPDATING('SALARY') THEN      -- cazul particular, înaintea celui general
      RAISE_APPLICATION_ERROR(-20813, 'salariul se modifica doar in timpul programului');
    ELSIF UPDATING THEN
      RAISE_APPLICATION_ERROR(-20812, 'actualizarea este permisa doar in timpul programului');
    ELSE
      RAISE_APPLICATION_ERROR(-20814, 'stergerea este permisa doar in timpul programului');
    END IF;
END;
/
-- simulăm ieșirea din program
UPDATE program_pnu SET zile_permise = 'NONE';
COMMIT;
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
VALUES (901, 'A', 'A901', SYSDATE, 'IT_PROG');
UPDATE emp_pnu SET last_name = 'X' WHERE employee_id = 100;
UPDATE emp_pnu SET salary = 1 WHERE employee_id = 100;
-- nicio linie
DELETE FROM emp_pnu WHERE employee_id = 9999;
-- restabilim programul
UPDATE program_pnu SET zile_permise = 'MON,TUE,WED,THU,FRI', ora_start = 8, ora_stop = 18;
COMMIT;
DROP TRIGGER tr_program_pnu;
-- #endregion
