DEFINE p_job = 'SA_REP'
DEFINE p_dep = ''
DEFINE p_sal = 9000
@/w/code/l6-filtreactive.sql
DEFINE p_job = ''
DEFINE p_dep = 80
@/w/code/l6-filtreactive.sql
DEFINE p_job = 'SA_REP'
@/w/code/l6-filtreactive.sql
DEFINE p_job = ''
DEFINE p_dep = ''
DEFINE p_sal = ''
@/w/code/l6-filtreactive.sql
PROMPT Planul pentru filtrul pe cheia primara: tiparul IS NULL OR
EXPLAIN PLAN SET STATEMENT_ID = 'a' FOR SELECT * FROM employees WHERE (:1 IS NULL OR employee_id = :1);
SELECT operation || ' ' || options AS pas FROM plan_table WHERE statement_id = 'a' ORDER BY id;
PROMPT Planul cu filtrul activ
EXPLAIN PLAN SET STATEMENT_ID = 'b' FOR SELECT * FROM employees WHERE employee_id = :1;
SELECT operation || ' ' || options AS pas FROM plan_table WHERE statement_id = 'b' ORDER BY id;
