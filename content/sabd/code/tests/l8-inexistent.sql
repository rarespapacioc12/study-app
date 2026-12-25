-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l8-inexistent.sql
PROMPT Angajatii de la (b) si cine ii refera:
SELECT e.employee_id AS cod, e.last_name AS nume, e.salary * e.commission_pct AS comision, (s.salary - e.salary) / 2 AS jumatate,
       (SELECT COUNT(*) FROM emp_pnu x WHERE x.manager_id = e.employee_id) AS subalterni,
       (SELECT COUNT(*) FROM dep_pnu x WHERE x.manager_id = e.employee_id) AS dep_condus,
       (SELECT COUNT(*) FROM lucreaza_pnu x WHERE x.employee_id = e.employee_id) AS proiecte,
       (SELECT COUNT(*) FROM istoric_pnu x WHERE x.employee_id = e.employee_id) AS istoric
FROM emp_pnu e JOIN emp_pnu s ON s.employee_id = e.manager_id
WHERE e.salary * e.commission_pct > (s.salary - e.salary) / 2 ORDER BY 1;
PROMPT Fara IS NOT NULL, varianta NOT EXISTS ar sterge un angajat fara departament:
SELECT last_name FROM emp_pnu e WHERE NOT EXISTS (SELECT 1 FROM dep_pnu d WHERE d.department_id = e.department_id);
SELECT COUNT(*) AS angajati FROM emp_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
