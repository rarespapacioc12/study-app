-- #region solutie
CREATE OR REPLACE PACKAGE verif_pkg_pnu AS
  PROCEDURE verifica (p_job IN emp_pnu.job_id%TYPE, p_dep IN emp_pnu.department_id%TYPE);
  PROCEDURE reincarca;
  FUNCTION nr_apeluri RETURN PLS_INTEGER;
END verif_pkg_pnu;
/
CREATE OR REPLACE PACKAGE BODY verif_pkg_pnu AS
  CURSOR c_comb IS
    SELECT DISTINCT job_id, department_id FROM emp_pnu;
  TYPE t_comb IS TABLE OF c_comb%ROWTYPE;
  g_comb t_comb;                           -- privat
  g_apeluri PLS_INTEGER := 0;              -- privat

  PROCEDURE reincarca IS
  BEGIN
    OPEN c_comb;
    FETCH c_comb BULK COLLECT INTO g_comb;
    CLOSE c_comb;
    DBMS_OUTPUT.PUT_LINE('combinatii incarcate: ' || g_comb.COUNT);
  END reincarca;

  PROCEDURE verifica (p_job IN emp_pnu.job_id%TYPE, p_dep IN emp_pnu.department_id%TYPE) IS
  BEGIN
    g_apeluri := g_apeluri + 1;
    FOR i IN 1 .. g_comb.COUNT LOOP
      IF g_comb(i).job_id = p_job AND g_comb(i).department_id = p_dep THEN
        RETURN;                            -- găsită
      END IF;
    END LOOP;
    RAISE_APPLICATION_ERROR(-20777, 'combinatia ' || p_job || ', ' || p_dep || ' nu exista');
  END verifica;

  FUNCTION nr_apeluri RETURN PLS_INTEGER IS
  BEGIN
    RETURN g_apeluri;
  END nr_apeluri;
BEGIN
  reincarca;                               -- la prima folosire în sesiune
END verif_pkg_pnu;
/
EXEC verif_pkg_pnu.verifica('IT_PROG', 60)
EXEC verif_pkg_pnu.verifica('SA_REP', 80)
EXEC DBMS_OUTPUT.PUT_LINE('apeluri: ' || verif_pkg_pnu.nr_apeluri)
-- #endregion
