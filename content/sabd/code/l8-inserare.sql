-- #region solutie
CREATE OR REPLACE PROCEDURE adauga_angajat_pnu (p_rec IN emp_pnu%ROWTYPE) IS
  e_parinte EXCEPTION;  PRAGMA EXCEPTION_INIT(e_parinte, -2291);
  e_check   EXCEPTION;  PRAGMA EXCEPTION_INIT(e_check, -2290);
BEGIN
  INSERT INTO emp_pnu VALUES p_rec;
  DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': adaugat');
EXCEPTION
  -- numele constrângerii apare în mesaj, cu majuscule
  WHEN DUP_VAL_ON_INDEX THEN
    IF INSTR(SQLERRM, 'PK_EMP_PNU') > 0 THEN
      DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': cod de angajat duplicat');
    ELSIF INSTR(SQLERRM, 'UK_EMP_EMAIL_PNU') > 0 THEN
      DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': e-mail duplicat, ' || p_rec.email);
    ELSE
      RAISE;
    END IF;
  WHEN e_parinte THEN
    IF INSTR(SQLERRM, 'FK_EMP_DEP_PNU') > 0 THEN
      DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': departament inexistent, ' || p_rec.department_id);
    ELSIF INSTR(SQLERRM, 'FK_EMP_JOB_PNU') > 0 THEN
      DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': job inexistent, ' || p_rec.job_id);
    ELSE
      RAISE;
    END IF;
  WHEN e_check THEN
    DBMS_OUTPUT.PUT_LINE(p_rec.employee_id || ': salariu invalid, ' || p_rec.salary);
END;
/
DECLARE
  v_model emp_pnu%ROWTYPE;
  v_rec   emp_pnu%ROWTYPE;
BEGIN
  v_model.employee_id   := 950;
  v_model.last_name     := 'Popescu';
  v_model.email         := 'POPESCU950';
  v_model.hire_date     := SYSDATE;
  v_model.job_id        := 'IT_PROG';
  v_model.salary        := 5000;
  v_model.department_id := 60;
  adauga_angajat_pnu(v_model);
  v_rec := v_model;  v_rec.email := 'ALTUL';                               adauga_angajat_pnu(v_rec);
  v_rec := v_model;  v_rec.employee_id := 951;                             adauga_angajat_pnu(v_rec);
  v_rec.email := 'P952';  v_rec.employee_id := 952;  v_rec.department_id := 999;  adauga_angajat_pnu(v_rec);
  v_rec.employee_id := 953;  v_rec.department_id := 60;  v_rec.job_id := 'X';      adauga_angajat_pnu(v_rec);
  v_rec.employee_id := 954;  v_rec.job_id := 'IT_PROG';  v_rec.salary := -1;       adauga_angajat_pnu(v_rec);
  ROLLBACK;
END;
/
-- #endregion
