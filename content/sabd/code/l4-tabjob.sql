-- #region solutie
CREATE OR REPLACE TYPE list_ang_pnu AS VARRAY(10) OF NUMBER(4);
/
CREATE TABLE job_emp_pnu (
  cod_job   NUMBER(3),
  titlu_job VARCHAR2(25),
  info      list_ang_pnu);
-- #endregion
