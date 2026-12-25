COLUMN message FORMAT A190
SET ERRORLOGGING ON
INSERT INTO dep_pnu VALUES (280, 'Cercetare', NULL, NULL);
DEFINE p_cod = 280
DEFINE p_loc = 1800
@/w/code/l2-locatie.sql
DEFINE p_cod = 999
@/w/code/l2-locatie.sql
DEFINE p_cod = 280
DEFINE p_loc = 9999
SET TERMOUT OFF
@/w/code/l2-locatie.sql
SET TERMOUT ON
SELECT SUBSTR(REPLACE(message, USER || '.'), 1, 90) AS message FROM sperrorlog;
SELECT location_id FROM dep_pnu WHERE department_id = 280;
PROMPT variabila din RETURNING, cand nu se modifica nicio linie:
DECLARE
  v_nume dep_pnu.department_name%TYPE := 'valoare veche';
BEGIN
  UPDATE dep_pnu SET location_id = 1800 WHERE department_id = 999 RETURNING department_name INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('[' || v_nume || '] ' || SQL%ROWCOUNT);
END;
/
ROLLBACK;
