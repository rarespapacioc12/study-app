-- numele și versiunea diferă de la un server la altul, deci nu le afișăm
COLUMN container NOPRINT
COLUMN utilizator NOPRINT
COLUMN banner_full NOPRINT
@/w/code/l1-container.sql
SELECT CASE WHEN SYS_CONTEXT('USERENV','CON_NAME') = 'CDB$ROOT' THEN 'radacina' ELSE 'PDB' END AS tip_container,
       CASE WHEN SYS_CONTEXT('USERENV','CON_ID') > 2 THEN 'da' ELSE 'nu' END AS cod_peste_2,
       CASE WHEN SYS_CONTEXT('USERENV','SESSION_USER') = USER THEN 'da' ELSE 'nu' END AS user_la_fel
FROM dual;
SELECT COUNT(*) AS versiuni FROM v$version WHERE banner_full LIKE 'Oracle%';
