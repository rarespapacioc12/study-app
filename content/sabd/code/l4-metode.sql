-- #region solutie
DECLARE
  v_lista1 list_ang_pnu := list_ang_pnu(100, 101);
  v_lista2 list_ang_pnu := list_ang_pnu();
  v_info   job_emp_pnu.info%TYPE;            -- NULL până la atribuire
  v_cod    job_emp_pnu.cod_job%TYPE := 1;
BEGIN
  -- metoda 1: constructorul direct în VALUES
  INSERT INTO job_emp_pnu VALUES (v_cod, 'Presedinte', list_ang_pnu(100));
  -- metoda 2: variabilă de tip colecție
  v_lista2.EXTEND(3);
  v_lista2(1) := 103;  v_lista2(2) := 104;  v_lista2(3) := 105;
  v_cod := v_cod + 1;
  INSERT INTO job_emp_pnu VALUES (v_cod, 'Programator', v_lista2);
  -- metoda 3: variabilă de tipul coloanei
  v_info := v_lista1;
  v_cod := v_cod + 1;
  INSERT INTO job_emp_pnu VALUES (v_cod, 'Conducere', v_info);
  -- a patra linie: colecția vine dintr-o interogare
  v_cod := v_cod + 1;
  INSERT INTO job_emp_pnu VALUES (v_cod, 'Contabil',
    CAST(MULTISET(SELECT employee_id FROM employees WHERE job_id = 'AC_ACCOUNT') AS list_ang_pnu));
END;
/
-- CARDINALITY acceptă doar tablouri imbricate, deci vectorul se convertește întâi
SELECT j.cod_job, j.titlu_job, j.info,
       CARDINALITY(CAST(MULTISET(SELECT COLUMN_VALUE FROM TABLE(j.info)) AS numtab_pnu)) AS nr_cardinality,
       (SELECT COUNT(*) FROM TABLE(j.info)) AS nr_table
FROM   job_emp_pnu j
ORDER  BY j.cod_job;
ROLLBACK;
-- #endregion
