@/w/code/l1-ierarhie.sql
PROMPT == cate persoane pe nivel
SELECT LEVEL AS nivel, COUNT(*) AS nr FROM employees START WITH employee_id = 100 CONNECT BY PRIOR employee_id = manager_id GROUP BY LEVEL ORDER BY 1;
PROMPT == PRIOR pus invers: urca, deci doar King
SELECT COUNT(*) AS linii FROM employees START WITH employee_id = 100 CONNECT BY employee_id = PRIOR manager_id;
