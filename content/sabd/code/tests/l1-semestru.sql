@/w/code/l1-semestru.sql
SELECT project_id, start_date FROM projects WHERE start_date >= DATE '2006-01-01' AND start_date < DATE '2006-07-01' ORDER BY 1;
