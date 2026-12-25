-- #region solutie
-- coloana abia adăugată este NULL: eroare
INSERT INTO TABLE(SELECT info FROM dep_pnu WHERE department_id = 10)
VALUES (ang_job_pnu(200, 'AD_ASST'));
-- colecție vidă în toate liniile
UPDATE dep_pnu SET info = info_pnu();
INSERT INTO TABLE(SELECT info FROM dep_pnu WHERE department_id = 10)
VALUES (ang_job_pnu(200, 'AD_ASST'));
SELECT d.department_id, i.cod_ang, i.job
FROM   dep_pnu d, TABLE(d.info) i;
-- #endregion
