-- numele generate (SYS_C...) diferă la fiecare creare, deci le mascăm aici
COLUMN conditie FORMAT A28
COLUMN r_constraint_name FORMAT A18
COLUMN trimite_la FORMAT A12
COLUMN constraint_name NOPRINT
@/w/code/l1-constrangeri.sql
COLUMN constraint_name CLEAR
COLUMN constraint_name FORMAT A20
COLUMN column_name FORMAT A15
SELECT constraint_name, constraint_type AS tip FROM user_constraints
WHERE table_name = 'EMP_PNU' AND generated = 'USER NAME' ORDER BY 2, 1;
SELECT constraint_name, column_name FROM user_cons_columns
WHERE table_name = 'EMP_PNU' AND constraint_name LIKE 'FK%' ORDER BY 1;
