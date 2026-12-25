-- Lab 7, 3.1: functie care intoarce titlul unui job
-- #region solutie
CREATE OR REPLACE FUNCTION get_job_pnu (p_id IN jobs.job_id%TYPE)
  RETURN jobs.job_title%TYPE IS
  v_titlu jobs.job_title%TYPE;
BEGIN
  SELECT job_title INTO v_titlu FROM jobs WHERE job_id = p_id;
  RETURN v_titlu;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RETURN NULL;                                       -- jobul nu exista
END get_job_pnu;
/
VARIABLE g_titlu VARCHAR2(35)
EXECUTE :g_titlu := get_job_pnu('IT_PROG')
PRINT g_titlu
-- #endregion
SELECT NVL(get_job_pnu('NIMIC'), 'NULL') AS job_inexistent FROM dual;
