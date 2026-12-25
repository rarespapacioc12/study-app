-- Lab 6, 3.2: regiuni, tari, orase intr-o singura cerere
-- #region solutie
DECLARE
  CURSOR c_reg IS
    SELECT r.region_name,
           CURSOR(SELECT c.country_name,
                         CURSOR(SELECT l.city FROM locations l
                                WHERE l.country_id = c.country_id ORDER BY l.city)
                  FROM countries c
                  WHERE c.region_id = r.region_id ORDER BY c.country_name)
    FROM regions r ORDER BY r.region_id;
  v_reg   regions.region_name%TYPE;
  v_tara  countries.country_name%TYPE;
  v_oras  locations.city%TYPE;
  v_tari  SYS_REFCURSOR;
  v_orase SYS_REFCURSOR;
  v_total PLS_INTEGER := 0;
BEGIN
  OPEN c_reg;
  LOOP
    FETCH c_reg INTO v_reg, v_tari;
    EXIT WHEN c_reg%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_reg);
    LOOP
      FETCH v_tari INTO v_tara, v_orase;
      EXIT WHEN v_tari%NOTFOUND;
      DBMS_OUTPUT.PUT_LINE('   ' || v_tara);
      LOOP
        FETCH v_orase INTO v_oras;
        EXIT WHEN v_orase%NOTFOUND;
        DBMS_OUTPUT.PUT_LINE('      ' || v_oras);
        v_total := v_total + 1;
      END LOOP;
    END LOOP;
  END LOOP;
  CLOSE c_reg;
  DBMS_OUTPUT.PUT_LINE('Orase in total: ' || v_total);
END;
/
-- #endregion
SELECT COUNT(*) AS orase_in_locations FROM locations;
