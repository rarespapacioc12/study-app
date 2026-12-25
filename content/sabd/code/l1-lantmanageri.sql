COLUMN lant FORMAT A50
-- #region solutie
-- a) pornim de la fiecare angajat și urcăm; frunza este directorul
SELECT CONNECT_BY_ROOT employee_id AS cod,
       SUBSTR(SYS_CONNECT_BY_PATH(last_name, ' > '), 4) AS lant
FROM   employees
WHERE  CONNECT_BY_ISLEAF = 1                    -- păstrăm doar drumurile complete
CONNECT BY employee_id = PRIOR manager_id       -- următorul este șeful celui curent
ORDER  BY cod;

-- b) WITH recursiv
WITH urca (cod, sef, lant) AS (
  SELECT employee_id, manager_id, CAST(last_name AS VARCHAR2(200))
  FROM   employees                               -- ancora: fiecare angajat
  UNION ALL
  SELECT u.cod, m.manager_id, u.lant || ' > ' || m.last_name
  FROM   urca u JOIN employees m ON m.employee_id = u.sef
)
SELECT cod, lant
FROM   urca
WHERE  sef IS NULL                               -- am ajuns la director
ORDER  BY cod;
-- #endregion
