-- #region solutie
UPDATE TABLE(SELECT info FROM dep_pnu WHERE department_id = 10) i
SET    i.job = 'AD_VP'
WHERE  i.cod_ang = 200;
SELECT i.cod_ang, i.job
FROM   dep_pnu d, TABLE(d.info) i
WHERE  d.department_id = 10;
DELETE FROM TABLE(SELECT info FROM dep_pnu WHERE department_id = 10) i
WHERE  i.cod_ang = 200;
SELECT CARDINALITY(info) AS nr_dupa_stergere
FROM   dep_pnu
WHERE  department_id = 10;
-- #endregion
