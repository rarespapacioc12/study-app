-- #region solutie
CREATE TABLE new_emp_pnu AS SELECT * FROM emp_pnu;
CREATE TABLE new_dep_pnu AS SELECT * FROM dep_pnu;
ALTER TABLE new_emp_pnu ADD CONSTRAINT pk_new_emp_pnu PRIMARY KEY (employee_id);
ALTER TABLE new_dep_pnu ADD CONSTRAINT pk_new_dep_pnu PRIMARY KEY (department_id);

CREATE OR REPLACE VIEW view_emp_pnu AS
SELECT e.employee_id, e.last_name, e.salary, e.department_id, e.email, e.job_id,
       d.department_name, d.location_id
FROM   new_emp_pnu e JOIN new_dep_pnu d ON d.department_id = e.department_id;

INSERT INTO view_emp_pnu
VALUES (901, 'Ionescu', 5000, 300, 'IONESCU', 'IT_PROG', 'Cercetare', 1700);
-- #endregion
