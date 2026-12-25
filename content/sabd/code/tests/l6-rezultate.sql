DEFINE p_job = 'SA_REP'
DEFINE p_dep = ''
DEFINE p_sal = 9000
@/w/code/l6-rezultate.sql
SELECT last_name, salary FROM rezultate_dyn_pnu ORDER BY salary DESC, last_name FETCH FIRST 3 ROWS ONLY;
DEFINE p_job = ''
DEFINE p_dep = 80
@/w/code/l6-rezultate.sql
DEFINE p_dep = ''
DEFINE p_sal = ''
@/w/code/l6-rezultate.sql
PROMPT Variabila de legatura in LDD: eroare intentionata
BEGIN
  EXECUTE IMMEDIATE 'CREATE TABLE t_dyn_pnu AS SELECT * FROM employees WHERE job_id = :j' USING 'SA_REP';
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('ORA' || SQLCODE);
END;
/
DROP TABLE rezultate_dyn_pnu PURGE;
