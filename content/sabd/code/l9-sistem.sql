-- #region solutie
CREATE TABLE jurnal_ddl_pnu (nr NUMBER GENERATED ALWAYS AS IDENTITY, eveniment VARCHAR2(30), tip VARCHAR2(30), nume VARCHAR2(128));
CREATE OR REPLACE TRIGGER tr_ddl_pnu
  AFTER DDL ON SCHEMA
BEGIN
  INSERT INTO jurnal_ddl_pnu (eveniment, tip, nume)
  VALUES (ORA_SYSEVENT, ORA_DICT_OBJ_TYPE, ORA_DICT_OBJ_NAME);
END;
/
CREATE TABLE proba_pnu (x NUMBER);
ALTER TABLE proba_pnu ADD (y NUMBER);
DROP TABLE proba_pnu PURGE;
SELECT eveniment, tip, nume FROM jurnal_ddl_pnu ORDER BY nr;
DROP TRIGGER tr_ddl_pnu;
DROP TABLE jurnal_ddl_pnu PURGE;
-- #endregion
