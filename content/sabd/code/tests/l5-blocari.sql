UPDATE emp_pnu SET salary = salary WHERE department_id = 50;
PROMPT A a blocat tot departamentul 50; in B:
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l5-blocari.b.inc
ROLLBACK;
UPDATE emp_pnu SET salary = salary WHERE employee_id BETWEEN 120 AND 129;
PROMPT A a blocat doar angajatii 120-129; in B:
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l5-blocari.b.inc
ROLLBACK;
PROMPT Dupa ROLLBACK in A; in B:
HOST sqlplus -s &_USER/studiu@&_CONNECT_IDENTIFIER @/w/code/tests/l5-blocari.b.inc
