-- #region solutie
BEGIN
  FOR r IN (SELECT employee_id, salary FROM emp_pnu WHERE department_id = 50 ORDER BY employee_id) LOOP
    BEGIN
      UPDATE emp_pnu
      SET    salary = CASE r.employee_id
                        WHEN 141 THEN -1              -- valoare greșită, intenționat
                        ELSE r.salary * 1.1
                      END
      WHERE  employee_id = r.employee_id;
    EXCEPTION
      WHEN OTHERS THEN
        log_eroare_pnu('marire dep 50, angajat ' || r.employee_id, SQLCODE, SQLERRM,
                       DBMS_UTILITY.FORMAT_ERROR_BACKTRACE);
    END;
  END LOOP;
END;
/
SELECT COUNT(*) AS mariti
FROM   emp_pnu n JOIN employees v ON v.employee_id = n.employee_id
WHERE  n.department_id = 50 AND n.salary = v.salary * 1.1;
SELECT unitate, cod FROM jurnal_erori_pnu WHERE unitate LIKE 'marire%';
ROLLBACK;
-- #endregion
