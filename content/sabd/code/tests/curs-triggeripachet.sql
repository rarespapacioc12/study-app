-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/curs-triggeripachet.sql
EXEC DBMS_OUTPUT.PUT_LINE('contor dupa eroare: ' || max_ang_pkg_pnu.g_n)
PROMPT Daca o constrangere opreste comanda intre cei doi triggeri, contorul ramane murdar:
UPDATE emp_pnu SET department_id = 999 WHERE employee_id = 100;
EXEC DBMS_OUTPUT.PUT_LINE('contor: ' || max_ang_pkg_pnu.g_n)
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
