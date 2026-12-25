COLUMN text_tab FORMAT A10
INSERT INTO org_tab_pnu SELECT LEVEL, 'Inregistrarea nr. ' || LEVEL FROM dual CONNECT BY LEVEL <= 70;
@/w/code/l2-paritate.sql
SELECT cod_tab, text_tab FROM org_tab_pnu WHERE cod_tab IN (7, 70) ORDER BY 1;
