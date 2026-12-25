-- #region solutie
CREATE OR REPLACE TRIGGER tr_demo_pnu
  BEFORE UPDATE OF salary, job_id ON emp_pnu
  FOR EACH ROW
BEGIN
  DBMS_OUTPUT.PUT_LINE('trigger: ' || :NEW.employee_id);
END;
/
SELECT trigger_name, trigger_type, triggering_event, status
FROM   user_triggers
WHERE  table_name = 'EMP_PNU';

ALTER TRIGGER tr_demo_pnu DISABLE;
-- nu afișează nimic
UPDATE emp_pnu SET salary = salary WHERE employee_id = 100;
SELECT status FROM user_triggers WHERE trigger_name = 'TR_DEMO_PNU';

ALTER TABLE emp_pnu ENABLE ALL TRIGGERS;
UPDATE emp_pnu SET salary = salary WHERE employee_id = 100;
ALTER TABLE emp_pnu DISABLE ALL TRIGGERS;
ALTER TABLE emp_pnu ENABLE ALL TRIGGERS;

SELECT column_name, column_usage FROM user_trigger_cols WHERE trigger_name = 'TR_DEMO_PNU' ORDER BY 1;
SET LONG 2000
SELECT DBMS_METADATA.GET_DDL('TRIGGER', 'TR_DEMO_PNU') AS ddl FROM dual;
DROP TRIGGER tr_demo_pnu;
-- #endregion
