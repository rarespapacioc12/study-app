COLUMN column_name FORMAT A14
-- #region solutie
CREATE OR REPLACE VIEW viz_emp_dep_pnu AS
SELECT e.employee_id AS cod_ang, e.last_name AS nume, e.email AS email, e.job_id AS functie,
       e.hire_date AS data_ang, e.department_id AS cod_dep, d.department_name AS nume_dep
FROM   emp_pnu e JOIN dep_pnu d ON d.department_id = e.department_id;

-- a) cu numele departamentului: ORA-01776
INSERT INTO viz_emp_dep_pnu (cod_ang, nume, email, functie, data_ang, cod_dep, nume_dep)
VALUES (303, 'Marin', 'MMARIN', 'IT_PROG', DATE '2006-01-15', 60, 'IT');

-- ce coloane sunt actualizabile
SELECT column_name, updatable, insertable, deletable
FROM   user_updatable_columns
WHERE  table_name = 'VIZ_EMP_DEP_PNU';

-- doar coloanele care vin din emp_pnu
INSERT INTO viz_emp_dep_pnu (cod_ang, nume, email, functie, data_ang, cod_dep)
VALUES (303, 'Marin', 'MMARIN', 'IT_PROG', DATE '2006-01-15', 60);
-- #endregion
