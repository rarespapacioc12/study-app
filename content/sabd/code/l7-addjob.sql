-- Lab 7, 2.3: inserarea unui job
-- #region solutie
CREATE TABLE jobs2_pnu AS SELECT * FROM jobs_pnu;
ALTER TABLE jobs2_pnu ADD CONSTRAINT pk_jobs2_pnu PRIMARY KEY (job_id);

CREATE OR REPLACE PROCEDURE add_job_pnu (p_id    IN jobs2_pnu.job_id%TYPE,
                                         p_title IN jobs2_pnu.job_title%TYPE) IS
BEGIN
  INSERT INTO jobs2_pnu (job_id, job_title) VALUES (p_id, p_title);
END add_job_pnu;
/
EXECUTE add_job_pnu('IT_DBA', 'Database Administrator')
SELECT job_id, job_title FROM jobs2_pnu WHERE job_id = 'IT_DBA';
-- #endregion
