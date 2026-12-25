-- #region solutie
DECLARE
  -- gol la citire = data de azi
  v_azi  DATE := NVL(TO_DATE('&p_data', 'DD-MM-YYYY'), SYSDATE);
  CURSOR c IS
    SELECT last_name, hire_date
    FROM   employees
    WHERE  hire_date >= DATE '2000-01-01' AND hire_date < DATE '2001-01-01'
    ORDER  BY hire_date, employee_id;
  v_luni PLS_INTEGER;
BEGIN
  FOR r IN c LOOP
    v_luni := TRUNC(MONTHS_BETWEEN(v_azi, r.hire_date));      -- luni întregi
    DBMS_OUTPUT.PUT_LINE(r.last_name || ': ' || TRUNC(v_luni / 12) || ' ani si ' || MOD(v_luni, 12) || ' luni' ||
      CASE WHEN MONTHS_BETWEEN(v_azi, r.hire_date) > 240 THEN ' - peste 20 de ani' END);
  END LOOP;
END;
/
-- #endregion
