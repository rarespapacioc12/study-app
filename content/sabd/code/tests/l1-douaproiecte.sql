@/w/code/l1-douaproiecte.sql
SELECT project_manager, COUNT(*) AS proiecte FROM projects GROUP BY project_manager ORDER BY 1;
