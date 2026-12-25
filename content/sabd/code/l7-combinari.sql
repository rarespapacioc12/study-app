-- Lab 7, 3.7 (*): combinari recursive si vechimea in luni
-- #region solutie
CREATE OR REPLACE FUNCTION combinari_pnu (p_n IN NUMBER, p_k IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_k < 0 OR p_k > p_n THEN
    RETURN 0;
  ELSIF p_k = 0 OR p_k = p_n THEN
    RETURN 1;                                          -- conditiile de oprire
  END IF;
  RETURN combinari_pnu(p_n - 1, p_k - 1) + combinari_pnu(p_n - 1, p_k);
END combinari_pnu;
/
SELECT combinari_pnu(5, 2) AS c5_2, combinari_pnu(10, 3) AS c10_3 FROM dual;

CREATE OR REPLACE FUNCTION vechime_luni_pnu (p_cod IN employees.employee_id%TYPE) RETURN NUMBER IS
  v_data employees.hire_date%TYPE;
BEGIN
  SELECT hire_date INTO v_data FROM employees WHERE employee_id = p_cod;
  RETURN TRUNC(MONTHS_BETWEEN(SYSDATE, v_data));       -- doar lunile intregi
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RETURN NULL;
END vechime_luni_pnu;
/
SELECT last_name, vechime_luni_pnu(employee_id) AS luni
FROM   employees WHERE department_id = 90 ORDER BY employee_id;
-- #endregion
