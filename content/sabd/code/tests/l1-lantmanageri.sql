@/w/code/l1-lantmanageri.sql
PROMPT == de sus in jos, de la director la angajat
COLUMN drum FORMAT A50
SELECT employee_id, SYS_CONNECT_BY_PATH(last_name, '/') AS drum FROM employees WHERE LEVEL = 4 START WITH manager_id IS NULL CONNECT BY PRIOR employee_id = manager_id ORDER BY 1 FETCH FIRST 3 ROWS ONLY;
