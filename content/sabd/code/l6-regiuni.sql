-- Lab 6, 3.1: regiuni si tari, secvential si cu expresie cursor
-- #region solutie
DECLARE
  v_nr PLS_INTEGER;
BEGIN
  DBMS_OUTPUT.PUT_LINE('--- Varianta 1: cicluri FOR imbricate');
  FOR r IN (SELECT region_id, region_name FROM regions ORDER BY region_id) LOOP
    DBMS_OUTPUT.PUT_LINE(r.region_name);
    v_nr := 0;
    FOR t IN (SELECT country_name FROM countries WHERE region_id = r.region_id ORDER BY country_name) LOOP
      DBMS_OUTPUT.PUT_LINE('   ' || t.country_name);
      v_nr := v_nr + 1;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE('   total: ' || v_nr);
  END LOOP;
END;
/
DECLARE
  CURSOR c_reg IS
    SELECT r.region_name,
           CURSOR(SELECT c.country_name FROM countries c
                  WHERE c.region_id = r.region_id ORDER BY c.country_name)
    FROM regions r ORDER BY r.region_id;
  v_reg    regions.region_name%TYPE;
  v_tari   SYS_REFCURSOR;                 -- primeste cursorul imbricat
  v_tara   countries.country_name%TYPE;
BEGIN
  DBMS_OUTPUT.PUT_LINE('--- Varianta 2: expresie cursor');
  OPEN c_reg;
  LOOP
    FETCH c_reg INTO v_reg, v_tari;       -- deschide automat cursorul imbricat
    EXIT WHEN c_reg%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_reg);
    LOOP
      FETCH v_tari INTO v_tara;
      EXIT WHEN v_tari%NOTFOUND;
      DBMS_OUTPUT.PUT_LINE('   ' || v_tara);
    END LOOP;
    DBMS_OUTPUT.PUT_LINE('   total: ' || v_tari%ROWCOUNT);
  END LOOP;
  CLOSE c_reg;                            -- inchide si cursoarele imbricate
END;
/
-- #endregion
