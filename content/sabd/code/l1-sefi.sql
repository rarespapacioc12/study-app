-- #region solutie
-- șef = apare ca manager_id la cel puțin un angajat
SELECT COUNT(DISTINCT manager_id) AS nr_sefi
FROM   employees;

SELECT ROUND(AVG(commission_pct), 4)         AS doar_cu_comision,
       ROUND(AVG(NVL(commission_pct, 0)), 4) AS toata_firma
FROM   employees;
-- #endregion
