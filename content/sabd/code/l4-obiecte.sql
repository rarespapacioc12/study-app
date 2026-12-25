-- #region solutie
CREATE OR REPLACE TYPE ang_job_pnu AS OBJECT (cod_ang NUMBER(6), job VARCHAR2(10));
/
CREATE OR REPLACE TYPE info_pnu AS TABLE OF ang_job_pnu;
/
ALTER TABLE dep_pnu ADD (info info_pnu)
  NESTED TABLE info STORE AS dep_info_nt_pnu;
-- #endregion
