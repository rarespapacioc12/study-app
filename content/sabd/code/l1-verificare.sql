-- #region solutie
DEFINE sufix = pnu
-- 1. copia are tot atâtea linii ca originalul?
SELECT tabel, linii_original, linii_copie,
       CASE WHEN linii_original = linii_copie THEN 'OK' ELSE 'DIFERIT' END AS stare
FROM (
  SELECT 'regions' AS tabel, (SELECT COUNT(*) FROM regions) AS linii_original,
         (SELECT COUNT(*) FROM reg_&sufix) AS linii_copie FROM dual UNION ALL
  SELECT 'countries',   (SELECT COUNT(*) FROM countries),   (SELECT COUNT(*) FROM tari_&sufix)       FROM dual UNION ALL
  SELECT 'locations',   (SELECT COUNT(*) FROM locations),   (SELECT COUNT(*) FROM loc_&sufix)        FROM dual UNION ALL
  SELECT 'departments', (SELECT COUNT(*) FROM departments), (SELECT COUNT(*) FROM dep_&sufix)        FROM dual UNION ALL
  SELECT 'jobs',        (SELECT COUNT(*) FROM jobs),        (SELECT COUNT(*) FROM jobs_&sufix)       FROM dual UNION ALL
  SELECT 'employees',   (SELECT COUNT(*) FROM employees),   (SELECT COUNT(*) FROM emp_&sufix)        FROM dual UNION ALL
  SELECT 'job_history', (SELECT COUNT(*) FROM job_history), (SELECT COUNT(*) FROM istoric_&sufix)    FROM dual UNION ALL
  SELECT 'job_grades',  (SELECT COUNT(*) FROM job_grades),  (SELECT COUNT(*) FROM job_grades_&sufix) FROM dual UNION ALL
  SELECT 'projects',    (SELECT COUNT(*) FROM projects),    (SELECT COUNT(*) FROM proiecte_&sufix)   FROM dual UNION ALL
  SELECT 'works_on',    (SELECT COUNT(*) FROM works_on),    (SELECT COUNT(*) FROM lucreaza_&sufix)   FROM dual);

-- 2. câte constrângeri de fiecare tip au cele 10 copii?
SELECT constraint_type AS tip,
       DECODE(constraint_type, 'P', 'cheie primara', 'R', 'cheie externa',
                               'U', 'unicitate', 'C', 'CHECK si NOT NULL') AS inseamna,
       COUNT(*) AS nr
FROM   user_constraints
WHERE  table_name IN (SELECT UPPER(COLUMN_VALUE || '_&sufix')
                      FROM TABLE(sys.odcivarchar2list('reg','tari','loc','dep','jobs','emp',
                                 'istoric','job_grades','proiecte','lucreaza')))
GROUP  BY constraint_type
ORDER  BY constraint_type;
-- #endregion
