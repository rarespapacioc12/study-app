COLUMN vechime FORMAT A10
COLUMN stare FORMAT A10
-- numarul de ani depinde de ziua rularii: fixam angajari relative la SYSDATE
UPDATE emp_pnu SET hire_date = ADD_MONTHS(TRUNC(SYSDATE), -65) WHERE employee_id = 100;
UPDATE emp_pnu SET hire_date = ADD_MONTHS(TRUNC(SYSDATE), -5)  WHERE employee_id = 101;
DEFINE p_cod = 100
@/w/code/l2-vechime.sql
DEFINE p_cod = 101
@/w/code/l2-vechime.sql
PROMPT dupa ambele variante (RPAD ruleaza ultima):
SELECT employee_id, vechime, NVL2(vechime, 'NOT NULL', 'NULL') AS stare FROM emp_pnu WHERE employee_id IN (100, 101) ORDER BY 1;
UPDATE emp_pnu SET vechime = 'de sters';
PROMPT doar bucla FOR:
BEGIN
  FOR r IN (SELECT employee_id, hire_date FROM emp_pnu WHERE employee_id IN (100, 101, 102)) LOOP
    DECLARE
      v_text emp_pnu.vechime%TYPE;
    BEGIN
      FOR i IN 1..TRUNC(MONTHS_BETWEEN(SYSDATE, r.hire_date) / 12) LOOP v_text := v_text || '#'; END LOOP;
      UPDATE emp_pnu SET vechime = v_text WHERE employee_id = r.employee_id
      AND NVL(v_text, 'gol') = NVL(RPAD('#', TRUNC(MONTHS_BETWEEN(SYSDATE, hire_date) / 12), '#'), 'gol');
      DBMS_OUTPUT.PUT_LINE(r.employee_id || ': FOR si RPAD dau acelasi rezultat: ' || CASE SQL%ROWCOUNT WHEN 1 THEN 'da' ELSE 'nu' END);
    END;
  END LOOP;
END;
/
ROLLBACK;
