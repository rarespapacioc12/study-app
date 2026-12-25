-- #region solutie
SELECT object_name, object_type, status
FROM   user_objects
WHERE  object_type LIKE 'PACKAGE%'
ORDER BY object_name, object_type;

SELECT procedure_name, overload
FROM   user_procedures
WHERE  object_name = 'EMP_PKG_PNU'
AND    procedure_name IS NOT NULL          -- linia fără nume este pachetul
ORDER BY procedure_name, overload;

SELECT text
FROM   user_source
WHERE  name = 'DEPT_PKG_PNU' AND type = 'PACKAGE'
ORDER BY line;
-- #endregion
