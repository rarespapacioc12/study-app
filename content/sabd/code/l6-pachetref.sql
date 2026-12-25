-- Lab 6, 1.5 (*): tip REF CURSOR si variabila cursor intr-un pachet. Eroarea este intentionata.
-- #region solutie
CREATE OR REPLACE PACKAGE pk_test_pnu IS
  TYPE t_ref IS REF CURSOR;
  v_c SYS_REFCURSOR;              -- variabila cursor la nivel de pachet
END pk_test_pnu;
/
SHOW ERRORS
-- Doar tipul este permis
CREATE OR REPLACE PACKAGE pk_test_pnu IS
  TYPE t_ref IS REF CURSOR;
END pk_test_pnu;
/
SHOW ERRORS
DROP PACKAGE pk_test_pnu;
-- #endregion
SELECT COUNT(*) AS pachete_ramase FROM user_objects WHERE object_name = 'PK_TEST_PNU';
