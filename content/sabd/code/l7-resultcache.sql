-- Lab 7, 5.1: RESULT_CACHE fata de functia obisnuita
-- #region solutie
CREATE OR REPLACE FUNCTION nume_job_pnu (p_id jobs_pnu.job_id%TYPE)
  RETURN jobs_pnu.job_title%TYPE RESULT_CACHE IS
  v_t jobs_pnu.job_title%TYPE;
BEGIN
  SELECT job_title INTO v_t FROM jobs_pnu WHERE job_id = p_id;
  RETURN v_t;
EXCEPTION
  WHEN NO_DATA_FOUND THEN RETURN NULL;
END nume_job_pnu;
/
CREATE OR REPLACE FUNCTION nume_job_nocache_pnu (p_id jobs_pnu.job_id%TYPE)
  RETURN jobs_pnu.job_title%TYPE IS
  v_t jobs_pnu.job_title%TYPE;
BEGIN
  SELECT job_title INTO v_t FROM jobs_pnu WHERE job_id = p_id;
  RETURN v_t;
EXCEPTION
  WHEN NO_DATA_FOUND THEN RETURN NULL;
END nume_job_nocache_pnu;
/
DECLARE
  c_n   CONSTANT PLS_INTEGER := 100000;
  v_t   jobs_pnu.job_title%TYPE;
  v_t0  PLS_INTEGER;
  v_cu  PLS_INTEGER;
  v_fara PLS_INTEGER;
BEGIN
  v_t0 := DBMS_UTILITY.GET_TIME;                       -- sutimi de secunda
  FOR i IN 1..c_n LOOP v_t := nume_job_nocache_pnu('IT_PROG'); END LOOP;
  v_fara := DBMS_UTILITY.GET_TIME - v_t0;
  v_t0 := DBMS_UTILITY.GET_TIME;
  FOR i IN 1..c_n LOOP v_t := nume_job_pnu('IT_PROG'); END LOOP;
  v_cu := DBMS_UTILITY.GET_TIME - v_t0;
  -- pentru timpi si raport: PUT_LINE(v_fara || ' ' || v_cu || ' ' || ROUND(v_fara / GREATEST(v_cu, 1), 1))
  DBMS_OUTPUT.PUT_LINE('RESULT_CACHE mai rapid: ' || CASE WHEN v_cu < v_fara THEN 'da' ELSE 'nu' END);
END;
/
UPDATE jobs_pnu SET job_title = 'Programator' WHERE job_id = 'IT_PROG';
COMMIT;
SELECT nume_job_pnu('IT_PROG') AS dupa_commit FROM dual;
-- #endregion
SELECT object_name, result_cache FROM user_procedures WHERE object_name LIKE 'NUME_JOB%' ORDER BY object_name;
