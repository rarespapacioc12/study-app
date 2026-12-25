-- Lab 7, 5.2: PRAGMA UDF si WITH FUNCTION
-- #region solutie
CREATE OR REPLACE FUNCTION f_plain_pnu (p_x NUMBER) RETURN NUMBER IS
BEGIN
  RETURN p_x * 2;
END f_plain_pnu;
/
CREATE OR REPLACE FUNCTION f_udf_pnu (p_x NUMBER) RETURN NUMBER IS
  PRAGMA UDF;
BEGIN
  RETURN p_x * 2;
END f_udf_pnu;
/
DECLARE
  v_s1 NUMBER; v_s2 NUMBER; v_s3 NUMBER;
  v_t0 PLS_INTEGER; v_plain PLS_INTEGER := 0; v_udf PLS_INTEGER := 0; v_expr PLS_INTEGER := 0;
BEGIN
  FOR i IN 1..3 LOOP                                   -- repetam, ca o intarziere de moment sa conteze mai putin
    v_t0 := DBMS_UTILITY.GET_TIME;
    SELECT SUM(f_plain_pnu(LEVEL)) INTO v_s1 FROM dual CONNECT BY LEVEL <= 200000;
    v_plain := v_plain + DBMS_UTILITY.GET_TIME - v_t0;
    v_t0 := DBMS_UTILITY.GET_TIME;
    SELECT SUM(f_udf_pnu(LEVEL)) INTO v_s2 FROM dual CONNECT BY LEVEL <= 200000;
    v_udf := v_udf + DBMS_UTILITY.GET_TIME - v_t0;
    v_t0 := DBMS_UTILITY.GET_TIME;
    SELECT SUM(LEVEL * 2) INTO v_s3 FROM dual CONNECT BY LEVEL <= 200000;
    v_expr := v_expr + DBMS_UTILITY.GET_TIME - v_t0;
  END LOOP;
  -- pentru timpi: PUT_LINE(v_plain || ' ' || v_udf || ' ' || v_expr)
  DBMS_OUTPUT.PUT_LINE('Sume egale: ' || CASE WHEN v_s1 = v_s2 AND v_s2 = v_s3 THEN 'da, ' || v_s1 ELSE 'nu' END);
  DBMS_OUTPUT.PUT_LINE('UDF mai rapid decat functia simpla: ' || CASE WHEN v_udf < v_plain THEN 'da' ELSE 'nu' END);
  DBMS_OUTPUT.PUT_LINE('Expresia SQL mai rapida decat functia simpla: ' || CASE WHEN v_expr < v_plain THEN 'da' ELSE 'nu' END);
END;
/
WITH
  FUNCTION bonus (p_sal NUMBER) RETURN NUMBER IS
  BEGIN
    RETURN CASE WHEN p_sal < 3000 THEN 0.20 WHEN p_sal < 7000 THEN 0.10 ELSE 0.05 END * p_sal;
  END;
SELECT last_name, salary, bonus(salary) AS bonus
FROM   employees WHERE department_id = 30 ORDER BY salary DESC
/
-- #endregion
