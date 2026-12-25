@/w/code/l7-addjob.sql
PROMPT A doua apelare
BEGIN
  add_job_pnu('IT_DBA', 'Database Administrator');
EXCEPTION
  WHEN DUP_VAL_ON_INDEX THEN DBMS_OUTPUT.PUT_LINE('DUP_VAL_ON_INDEX, ORA' || SQLCODE);
END;
/
SELECT COUNT(*) AS joburi FROM jobs2_pnu;
