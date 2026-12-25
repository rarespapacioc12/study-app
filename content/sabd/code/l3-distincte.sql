-- #region solutie
DECLARE
  TYPE t_multime IS TABLE OF BOOLEAN INDEX BY VARCHAR2(10);
  v_job t_multime;
  v_k   VARCHAR2(10);
BEGIN
  FOR r IN (SELECT job_id FROM employees) LOOP
    v_job(r.job_id) := TRUE;                 -- cheia repetata se suprascrie
  END LOOP;
  DBMS_OUTPUT.PUT_LINE(v_job.COUNT || ' joburi distincte');
  v_k := v_job.FIRST;
  WHILE v_k IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_k || ' ');
    v_k := v_job.NEXT(v_k);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
SELECT COUNT(DISTINCT job_id) AS joburi FROM employees;
-- #endregion
