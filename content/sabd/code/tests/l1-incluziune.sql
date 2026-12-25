COLUMN proiecte FORMAT A20
PROMPT == multimile de proiecte
SELECT employee_id, LISTAGG(project_id, ', ') WITHIN GROUP (ORDER BY project_id) AS proiecte FROM works_on GROUP BY employee_id ORDER BY 1;
@/w/code/l1-incluziune.sql
