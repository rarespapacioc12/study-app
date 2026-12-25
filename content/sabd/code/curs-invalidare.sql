-- Curs 7, slide-urile 13 si 14: ce modificari invalideaza subprogramele dependente
-- #region solutie
CREATE TABLE tinta_pnu (a NUMBER, b NUMBER);
CREATE OR REPLACE FUNCTION baza_pnu (p_x NUMBER) RETURN NUMBER IS BEGIN RETURN p_x; END;
/
CREATE OR REPLACE PROCEDURE dep_col_pnu IS            -- refera doar coloana a
  v_x NUMBER;
BEGIN
  SELECT MAX(a) INTO v_x FROM tinta_pnu;
END;
/
CREATE OR REPLACE PROCEDURE dep_var_pnu (p_x NUMBER) IS   -- variabila PL/SQL necalificata in cerere
  v_x NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_x FROM tinta_pnu WHERE b = p_x;
END;
/
CREATE OR REPLACE PROCEDURE dep_row_pnu IS            -- depinde de toata lista de coloane
  v_r tinta_pnu%ROWTYPE;
BEGIN
  NULL;
END;
/
CREATE OR REPLACE PROCEDURE dep_fun_pnu IS            -- depinde de baza_pnu
  v_x NUMBER;
BEGIN
  v_x := baza_pnu(1);
END;
/
-- arata starea si ce iese din recompilare
CREATE OR REPLACE PROCEDURE stare_pnu (p_pas VARCHAR2) AUTHID CURRENT_USER IS
  v_dupa user_objects.status%TYPE;
BEGIN
  DBMS_OUTPUT.PUT_LINE(p_pas);
  FOR r IN (SELECT object_name, status FROM user_objects
            WHERE object_name IN ('DEP_COL_PNU', 'DEP_VAR_PNU', 'DEP_ROW_PNU', 'DEP_FUN_PNU') ORDER BY object_name) LOOP
    IF r.status = 'INVALID' THEN
      BEGIN
        EXECUTE IMMEDIATE 'ALTER PROCEDURE ' || r.object_name || ' COMPILE';
      EXCEPTION WHEN OTHERS THEN NULL;                -- ORA-24344: compilat cu erori
      END;
      SELECT status INTO v_dupa FROM user_objects WHERE object_name = r.object_name;
      DBMS_OUTPUT.PUT_LINE('  ' || r.object_name || ': INVALID, dupa recompilare ' || v_dupa);
    ELSE
      DBMS_OUTPUT.PUT_LINE('  ' || r.object_name || ': VALID');
    END IF;
  END LOOP;
END;
/
EXECUTE stare_pnu('Initial')
ALTER TABLE tinta_pnu ADD (c NUMBER);
EXECUTE stare_pnu('Coloana noua')
ALTER TABLE tinta_pnu MODIFY (a VARCHAR2(10));
EXECUTE stare_pnu('Coloana a are alt tip')
CREATE OR REPLACE FUNCTION baza_pnu (p_x NUMBER) RETURN NUMBER IS BEGIN RETURN p_x + 1; END;
/
EXECUTE stare_pnu('Functia are alt corp')
CREATE OR REPLACE FUNCTION baza_pnu (p_x NUMBER, p_y NUMBER) RETURN NUMBER IS BEGIN RETURN p_x + p_y; END;
/
EXECUTE stare_pnu('Functia are alti parametri')
ALTER TABLE tinta_pnu RENAME COLUMN a TO a2;
EXECUTE stare_pnu('Coloana a nu mai exista')
DROP TABLE tinta_pnu PURGE;
EXECUTE stare_pnu('Tabelul sters')
-- #endregion
