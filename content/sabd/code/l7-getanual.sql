-- Lab 7, 3.3: salariul anual, fara NULL
-- #region solutie
CREATE OR REPLACE FUNCTION get_anual_pnu (p_sal IN emp_pnu.salary%TYPE,
                                          p_com IN emp_pnu.commission_pct%TYPE)
  RETURN NUMBER DETERMINISTIC IS
BEGIN
  RETURN NVL(p_sal, 0) * 12 * (1 + NVL(p_com, 0));
END get_anual_pnu;
/
SELECT employee_id, last_name, get_anual_pnu(salary, commission_pct) AS anual
FROM   emp_pnu
WHERE  department_id = 50
ORDER  BY employee_id;
-- #endregion
SELECT get_anual_pnu(NULL, NULL) AS ambele_null, get_anual_pnu(1000, NULL) AS fara_comision, get_anual_pnu(1000, 0.5) AS cu_comision FROM dual;
