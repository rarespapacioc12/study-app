@/w/code/l3-litere.sql
PROMPT verificare in SQL:
SELECT litera, COUNT(*) AS nr
FROM  (SELECT SUBSTR(UPPER(e.last_name), n.i, 1) AS litera
       FROM employees e JOIN (SELECT LEVEL AS i FROM dual CONNECT BY LEVEL <= 25) n ON n.i <= LENGTH(e.last_name))
WHERE  litera BETWEEN 'A' AND 'Z'
GROUP  BY litera ORDER BY nr DESC, litera FETCH FIRST 7 ROWS ONLY;
