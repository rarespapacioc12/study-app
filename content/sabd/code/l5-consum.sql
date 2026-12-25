-- #region solutie
DECLARE
  c_repetari CONSTANT PLS_INTEGER := 2000;       -- 107 linii sunt prea puține pentru sutimi de secundă
  CURSOR c_for   IS SELECT employee_id, last_name, salary AS s_for   FROM employees;
  CURSOR c_fetch IS SELECT employee_id, last_name, salary AS s_fetch FROM employees;
  CURSOR c_bulk  IS SELECT employee_id, last_name, salary AS s_bulk  FROM employees;
  TYPE t_ang IS TABLE OF c_bulk%ROWTYPE;
  v_ang     c_fetch%ROWTYPE;
  v_toti    t_ang;
  v_start   NUMBER;
  v_t_for   NUMBER;
  v_t_fetch NUMBER;
  v_t_bulk  NUMBER;
BEGIN
  v_start := DBMS_UTILITY.GET_TIME;
  FOR k IN 1..c_repetari LOOP
    FOR r IN c_for LOOP NULL; END LOOP;
  END LOOP;
  v_t_for := DBMS_UTILITY.GET_TIME - v_start;
  v_start := DBMS_UTILITY.GET_TIME;
  FOR k IN 1..c_repetari LOOP
    OPEN c_fetch;
    LOOP
      FETCH c_fetch INTO v_ang;
      EXIT WHEN c_fetch%NOTFOUND;
    END LOOP;
    CLOSE c_fetch;
  END LOOP;
  v_t_fetch := DBMS_UTILITY.GET_TIME - v_start;
  v_start := DBMS_UTILITY.GET_TIME;
  FOR k IN 1..c_repetari LOOP
    OPEN c_bulk;
    FETCH c_bulk BULK COLLECT INTO v_toti;
    CLOSE c_bulk;
  END LOOP;
  v_t_bulk := DBMS_UTILITY.GET_TIME - v_start;
  -- la tine afișează și cele trei valori
  DBMS_OUTPUT.PUT_LINE('FOR mai rapid decat FETCH linie cu linie: ' || CASE WHEN v_t_for  < v_t_fetch THEN 'da' ELSE 'nu' END);
  DBMS_OUTPUT.PUT_LINE('BULK mai rapid decat FETCH linie cu linie: ' || CASE WHEN v_t_bulk < v_t_fetch THEN 'da' ELSE 'nu' END);
END;
/
-- câte apeluri FETCH a primit motorul SQL la o parcurgere (cere drept de citire pe v$sql)
SELECT CASE WHEN sql_text LIKE '%S_FOR%' THEN 'FOR cursor'
            WHEN sql_text LIKE '%S_FETCH%' THEN 'FETCH linie cu linie' ELSE 'BULK COLLECT' END AS metoda,
       SUM(fetches) / SUM(executions) AS fetch_pe_parcurgere
FROM   v$sql
WHERE  parsing_schema_name = USER AND REGEXP_LIKE(sql_text, '^SELECT EMPLOYEE_ID.*S_(FOR|FETCH|BULK) ')
GROUP  BY CASE WHEN sql_text LIKE '%S_FOR%' THEN 'FOR cursor'
               WHEN sql_text LIKE '%S_FETCH%' THEN 'FETCH linie cu linie' ELSE 'BULK COLLECT' END
ORDER  BY 2 DESC;
-- #endregion
