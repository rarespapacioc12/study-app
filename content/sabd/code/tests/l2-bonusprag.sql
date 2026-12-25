DEFINE p_dep = 90
DEFINE p_procent = 100
@/w/code/l2-bonusprag.sql
SELECT cod_ang, valoare FROM bonus_pnu ORDER BY cod_ang;
DEFINE p_procent = 80
@/w/code/l2-bonusprag.sql
SELECT cod_ang, valoare FROM bonus_pnu ORDER BY cod_ang;
ROLLBACK;
