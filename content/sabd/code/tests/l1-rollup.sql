COLUMN departament FORMAT A22
@/w/code/l1-rollup.sql
PROMPT == ROLLUP fata de CUBE: cate linii de fiecare fel (gd = GROUPING(dep), gj = GROUPING(job))
SELECT gd, gj, COUNT(*) AS linii FROM (SELECT GROUPING(department_id) gd, GROUPING(job_id) gj FROM employees GROUP BY ROLLUP(department_id, job_id)) GROUP BY gd, gj ORDER BY 1, 2;
SELECT gd, gj, COUNT(*) AS linii FROM (SELECT GROUPING(department_id) gd, GROUPING(job_id) gj FROM employees GROUP BY CUBE(department_id, job_id)) GROUP BY gd, gj ORDER BY 1, 2;
