-- #region solutie
CREATE OR REPLACE TRIGGER tr_ord1_pnu BEFORE UPDATE ON dep_pnu
BEGIN
  INSERT INTO ordine_pnu (mesaj) VALUES ('BEFORE STATEMENT');
END;
/
CREATE OR REPLACE TRIGGER tr_ord2_pnu BEFORE UPDATE ON dep_pnu FOR EACH ROW
BEGIN
  INSERT INTO ordine_pnu (mesaj) VALUES ('BEFORE ROW ' || :OLD.department_id);
END;
/
CREATE OR REPLACE TRIGGER tr_ord3_pnu AFTER UPDATE ON dep_pnu FOR EACH ROW
BEGIN
  INSERT INTO ordine_pnu (mesaj) VALUES ('AFTER ROW ' || :OLD.department_id);
END;
/
CREATE OR REPLACE TRIGGER tr_ord4_pnu AFTER UPDATE ON dep_pnu
BEGIN
  INSERT INTO ordine_pnu (mesaj) VALUES ('AFTER STATEMENT');
END;
/
UPDATE dep_pnu SET department_name = department_name WHERE department_id IN (10, 20);
SELECT mesaj FROM ordine_pnu ORDER BY nr;
ROLLBACK;
UPDATE dep_pnu SET department_name = department_name WHERE department_id = 999;
SELECT mesaj FROM ordine_pnu ORDER BY nr;
-- înainte de DROP: comanda DROP face COMMIT implicit
ROLLBACK;
DROP TRIGGER tr_ord1_pnu;
DROP TRIGGER tr_ord2_pnu;
DROP TRIGGER tr_ord3_pnu;
DROP TRIGGER tr_ord4_pnu;
-- #endregion
