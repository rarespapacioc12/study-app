-- #region solutie
CREATE OR REPLACE TRIGGER tr_program_pnu
  BEFORE INSERT ON emp_pnu
BEGIN
  verifica_program_pnu;   -- ridică -20810 în afara programului
END;
/
-- #endregion
