-- #region solutie
CREATE OR REPLACE PROCEDURE log_eroare_pnu (
  p_unitate IN jurnal_erori_pnu.unitate%TYPE,
  p_cod     IN jurnal_erori_pnu.cod%TYPE,
  p_msg     IN jurnal_erori_pnu.mesaj%TYPE,
  p_bt      IN jurnal_erori_pnu.backtrace%TYPE
) IS
  PRAGMA AUTONOMOUS_TRANSACTION;
BEGIN
  INSERT INTO jurnal_erori_pnu (unitate, cod, mesaj, backtrace)
  VALUES (p_unitate, p_cod, SUBSTR(p_msg, 1, 512), SUBSTR(p_bt, 1, 4000));
  COMMIT;   -- închide doar tranzacția autonomă
END;
/
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (306, 'Test');
  err_p1_pnu;
EXCEPTION
  WHEN OTHERS THEN
    log_eroare_pnu('bloc 4.2', SQLCODE, SQLERRM, DBMS_UTILITY.FORMAT_ERROR_BACKTRACE);
    ROLLBACK;
    RAISE;
END;
/
SELECT COUNT(*) AS dep_306 FROM dep_pnu WHERE department_id = 306;
SELECT unitate, cod, mesaj FROM jurnal_erori_pnu;
-- #endregion
