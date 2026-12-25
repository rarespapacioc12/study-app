-- Lab 7, 5.4: jurnal cu tranzactie autonoma si fara
-- #region solutie
CREATE TABLE log_tab_pnu (data_ora TIMESTAMP, mesaj VARCHAR2(200));

CREATE OR REPLACE PROCEDURE scrie_log_pnu (p_mesaj VARCHAR2) IS
  PRAGMA AUTONOMOUS_TRANSACTION;
BEGIN
  INSERT INTO log_tab_pnu (data_ora, mesaj) VALUES (SYSTIMESTAMP, p_mesaj);
  COMMIT;                                              -- incheie doar tranzactia autonoma
END scrie_log_pnu;
/
CREATE OR REPLACE PROCEDURE scrie_log_simplu_pnu (p_mesaj VARCHAR2) IS
BEGIN
  INSERT INTO log_tab_pnu (data_ora, mesaj) VALUES (SYSTIMESTAMP, p_mesaj);
  COMMIT;                                              -- incheie tranzactia apelantului!
END scrie_log_simplu_pnu;
/
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (301, 'Test autonom');
  scrie_log_pnu('inserare 301');
  ROLLBACK;
END;
/
BEGIN
  INSERT INTO dep_pnu (department_id, department_name) VALUES (302, 'Test simplu');
  scrie_log_simplu_pnu('inserare 302');
  ROLLBACK;                                            -- prea tarziu
END;
/
SELECT department_id, department_name FROM dep_pnu WHERE department_id IN (301, 302);
SELECT mesaj FROM log_tab_pnu ORDER BY data_ora;

DELETE FROM dep_pnu WHERE department_id IN (301, 302);
DELETE FROM log_tab_pnu;
COMMIT;
-- #endregion
SELECT (SELECT COUNT(*) FROM dep_pnu) AS departamente, (SELECT COUNT(*) FROM log_tab_pnu) AS jurnal FROM dual;
