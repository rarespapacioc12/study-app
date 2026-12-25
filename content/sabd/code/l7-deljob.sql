-- Lab 7, 2.5: stergerea unui job; foloseste jobs2_pnu de la 2.3
-- #region solutie
CREATE OR REPLACE PROCEDURE del_job_pnu (p_id IN jobs2_pnu.job_id%TYPE) IS
BEGIN
  DELETE FROM jobs2_pnu WHERE job_id = p_id;
  IF SQL%NOTFOUND THEN
    RAISE_APPLICATION_ERROR(-20203, 'Niciun job sters: ' || p_id || ' nu exista');
  END IF;
END del_job_pnu;
/
EXECUTE del_job_pnu('IT_DBA')
BEGIN
  del_job_pnu('IT_WEB');
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
COMMIT;
-- #endregion
SELECT COUNT(*) AS joburi, COUNT(CASE WHEN job_id = 'IT_DBA' THEN 1 END) AS it_dba FROM jobs2_pnu;
