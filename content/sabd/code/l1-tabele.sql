-- #region solutie
-- toate tabelele schemei și numărul lor
SELECT table_name FROM user_tables ORDER BY table_name;
SELECT COUNT(*) AS nr_tabele FROM user_tables;

-- cele 9 tabele HR plus job_grades
SELECT table_name
FROM   user_tables
WHERE  table_name IN ('REGIONS','COUNTRIES','LOCATIONS','DEPARTMENTS','JOBS',
                      'EMPLOYEES','JOB_HISTORY','PROJECTS','WORKS_ON','JOB_GRADES')
ORDER  BY table_name;

-- vizualizarea
SELECT view_name FROM user_views WHERE view_name = 'EMP_DETAILS_VIEW';
-- #endregion
