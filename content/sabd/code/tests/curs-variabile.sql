DEFINE p_dep = 50
@/w/code/curs-variabile.sql
DEFINE p_dep = 90
@/w/code/curs-variabile.sql
PROMPT == substitutia este inlocuire de text: "50 OR 1 = 1"
DEFINE p_dep = "50 OR 1 = 1"
SELECT COUNT(*) AS linii FROM employees WHERE department_id = &p_dep;
