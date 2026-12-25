-- Lab 7, 2.4: modificarea denumirii unui job; foloseste jobs2_pnu de la 2.3
-- #region solutie
CREATE OR REPLACE PROCEDURE upd_job_pnu (p_id    IN jobs2_pnu.job_id%TYPE,
                                         p_title IN jobs2_pnu.job_title%TYPE) IS
BEGIN
  UPDATE jobs2_pnu SET job_title = p_title WHERE job_id = p_id;
  IF SQL%NOTFOUND THEN
    RAISE_APPLICATION_ERROR(-20202, 'Nicio actualizare: jobul ' || p_id || ' nu exista');
  END IF;
END upd_job_pnu;
/
EXECUTE upd_job_pnu('IT_DBA', 'Data Administrator')
SELECT job_title FROM jobs2_pnu WHERE job_id = 'IT_DBA';
BEGIN
  upd_job_pnu('IT_WEB', 'Web master');
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
-- Aceeasi procedura, cu verificarea comentata
CREATE OR REPLACE PROCEDURE upd_job_pnu (p_id    IN jobs2_pnu.job_id%TYPE,
                                         p_title IN jobs2_pnu.job_title%TYPE) IS
BEGIN
  UPDATE jobs2_pnu SET job_title = p_title WHERE job_id = p_id;
  -- IF SQL%NOTFOUND THEN
  --   RAISE_APPLICATION_ERROR(-20202, 'Nicio actualizare: jobul ' || p_id || ' nu exista');
  -- END IF;
END upd_job_pnu;
/
BEGIN
  upd_job_pnu('IT_WEB', 'Web master');
  DBMS_OUTPUT.PUT_LINE('Fara verificare: apelul s-a incheiat fara eroare');
END;
/
-- #endregion
SELECT COUNT(*) AS it_web FROM jobs2_pnu WHERE job_id = 'IT_WEB';
