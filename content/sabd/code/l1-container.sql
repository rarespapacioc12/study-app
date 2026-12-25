-- #region solutie
SELECT SYS_CONTEXT('USERENV','CON_NAME')     AS container,
       SYS_CONTEXT('USERENV','SESSION_USER') AS utilizator
FROM   dual;

SELECT banner_full FROM v$version;
-- #endregion
