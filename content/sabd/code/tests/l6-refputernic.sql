DEFINE p_opt = 1
@/w/code/l6-refputernic.sql
DEFINE p_opt = 2
@/w/code/l6-refputernic.sql
DEFINE p_opt = 3
@/w/code/l6-refputernic.sql
DEFINE p_opt = 7
@/w/code/l6-refputernic.sql
PROMPT Verificare
SELECT COUNT(*) toate, COUNT(CASE WHEN salary BETWEEN 10000 AND 20000 THEN 1 END) intre, COUNT(CASE WHEN TO_CHAR(hire_date, 'YYYY') = '1990' THEN 1 END) in_1990 FROM emp_pnu;
