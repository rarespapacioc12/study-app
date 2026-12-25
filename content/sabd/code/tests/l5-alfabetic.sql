@/w/code/l5-alfabetic.sql
PROMPT ROWNUM fara subcerere da aceleasi linii?
SELECT CASE WHEN COUNT(*) = 5 THEN 'da' ELSE 'nu' END AS la_fel FROM
 (SELECT * FROM (SELECT last_name, first_name FROM employees WHERE ROWNUM <= 5 ORDER BY last_name, first_name)
  INTERSECT SELECT * FROM (SELECT last_name, first_name FROM employees ORDER BY last_name, first_name) WHERE ROWNUM <= 5);
