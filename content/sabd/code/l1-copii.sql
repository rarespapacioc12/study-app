-- #region solutie
DEFINE sufix = pnu
-- blocul de la început: șterge copiile vechi, dacă există
BEGIN
  FOR t IN (SELECT table_name FROM user_tables
            WHERE  table_name IN (UPPER('emp_&sufix'), UPPER('dep_&sufix'), UPPER('jobs_&sufix'))) LOOP
    EXECUTE IMMEDIATE 'DROP TABLE ' || t.table_name || ' CASCADE CONSTRAINTS PURGE';
  END LOOP;
END;
/
-- coloanele și datele
CREATE TABLE jobs_&sufix AS SELECT * FROM jobs;
CREATE TABLE dep_&sufix  AS SELECT * FROM departments;
CREATE TABLE emp_&sufix  AS SELECT * FROM employees;

-- constrângerile care nu se copiază
ALTER TABLE jobs_&sufix ADD CONSTRAINT pk_jobs_&sufix PRIMARY KEY (job_id);
ALTER TABLE dep_&sufix  ADD CONSTRAINT pk_dep_&sufix  PRIMARY KEY (department_id);
ALTER TABLE emp_&sufix  ADD CONSTRAINT pk_emp_&sufix  PRIMARY KEY (employee_id);
ALTER TABLE emp_&sufix  ADD CONSTRAINT ck_emp_sal_&sufix CHECK (salary > 0);
ALTER TABLE emp_&sufix  ADD CONSTRAINT fk_emp_dep_&sufix
  FOREIGN KEY (department_id) REFERENCES dep_&sufix(department_id);
ALTER TABLE emp_&sufix  ADD CONSTRAINT fk_emp_job_&sufix
  FOREIGN KEY (job_id) REFERENCES jobs_&sufix(job_id);
ALTER TABLE emp_&sufix  ADD CONSTRAINT fk_emp_mgr_&sufix
  FOREIGN KEY (manager_id) REFERENCES emp_&sufix(employee_id);
-- #endregion
