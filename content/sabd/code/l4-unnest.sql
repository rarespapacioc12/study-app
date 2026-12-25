-- #region solutie
SELECT d.department_id, d.department_name, i.cod_ang, i.job
FROM   dep_pnu d, TABLE(d.info) i
ORDER  BY d.department_id, i.cod_ang;
-- numai departamentele care au agenți
SELECT d.department_id, COUNT(*) AS nr_sa_rep
FROM   dep_pnu d, TABLE(d.info) i
WHERE  i.job = 'SA_REP'
GROUP  BY d.department_id
ORDER  BY d.department_id;
-- toate departamentele, și cele cu zero
SELECT d.department_id,
       (SELECT COUNT(*) FROM TABLE(d.info) i WHERE i.job = 'SA_REP') AS nr_sa_rep
FROM   dep_pnu d
ORDER  BY d.department_id;
-- #endregion
