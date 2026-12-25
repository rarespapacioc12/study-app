@/w/code/l4-obiecte.sql
@/w/code/l4-completare.sql
SELECT SUM(CARDINALITY(info)) AS total, COUNT(CASE WHEN info IS NULL THEN 1 END) AS nule, COUNT(CASE WHEN info IS EMPTY THEN 1 END) AS vide FROM dep_pnu;
