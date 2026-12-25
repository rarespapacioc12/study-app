-- Vechimea depinde de data rularii: se afiseaza doar comparatia cu un calcul separat.
SET TERMOUT OFF
@/w/code/l7-combinari.sql
SET TERMOUT ON
SELECT combinari_pnu(5, 2) AS c5_2, combinari_pnu(10, 3) AS c10_3, combinari_pnu(4, 0) AS c4_0, combinari_pnu(3, 5) AS c3_5 FROM dual;
SELECT last_name, CASE WHEN SYSDATE >= ADD_MONTHS(hire_date, vechime_luni_pnu(employee_id))
                        AND SYSDATE < ADD_MONTHS(hire_date, vechime_luni_pnu(employee_id) + 1) THEN 'da' ELSE 'nu' END AS luni_corecte
FROM employees WHERE department_id = 90 ORDER BY employee_id;
SELECT NVL(TO_CHAR(vechime_luni_pnu(999)), 'NULL') AS cod_inexistent FROM dual;
