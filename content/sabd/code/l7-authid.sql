-- Lab 7, 5.5: procedura cu drepturile apelantului
-- #region solutie
CREATE OR REPLACE PROCEDURE sterge_tabel_pnu (p_nume IN VARCHAR2)
  AUTHID CURRENT_USER IS
BEGIN
  EXECUTE IMMEDIATE 'DROP TABLE ' || DBMS_ASSERT.SIMPLE_SQL_NAME(p_nume) || ' PURGE';
END sterge_tabel_pnu;
/
SELECT object_name, authid FROM user_procedures WHERE object_name = 'STERGE_TABEL_PNU';

CREATE TABLE de_sters_pnu (id NUMBER);
EXECUTE sterge_tabel_pnu('de_sters_pnu')
SELECT COUNT(*) AS mai_exista FROM user_tables WHERE table_name = 'DE_STERS_PNU';
BEGIN
  sterge_tabel_pnu('emp_pnu CASCADE CONSTRAINTS');     -- nu este un nume simplu
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
-- #endregion
SELECT COUNT(*) AS emp_pnu_exista FROM user_tables WHERE table_name = 'EMP_PNU';
