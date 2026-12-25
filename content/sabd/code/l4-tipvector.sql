-- #region solutie
-- tipul se creează o singură dată și rămâne în dicționar
CREATE OR REPLACE TYPE proiect_pnu AS VARRAY(50) OF VARCHAR2(15);
/
CREATE TABLE test_pnu (
  cod_ang          NUMBER(4),
  proiecte_alocate proiect_pnu);
-- #endregion
