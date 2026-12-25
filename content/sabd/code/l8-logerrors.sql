-- #region solutie
EXEC DBMS_ERRLOG.CREATE_ERROR_LOG('EMP_PNU')

INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
SELECT employee_id, last_name, email, hire_date, job_id
FROM   employees
WHERE  department_id = 90
UNION ALL
SELECT 1500, 'Nou', 'NOU1500', SYSDATE, 'IT_PROG' FROM dual
LOG ERRORS INTO err$_emp_pnu ('lot1') REJECT LIMIT UNLIMITED;

SELECT COUNT(*) AS angajati FROM emp_pnu;
SELECT employee_id, ora_err_number$, ora_err_tag$, ora_err_mesg$
FROM   err$_emp_pnu
ORDER BY TO_NUMBER(employee_id);
ROLLBACK;
SELECT COUNT(*) AS erori_dupa_rollback FROM err$_emp_pnu;
DROP TABLE err$_emp_pnu PURGE;
-- #endregion
