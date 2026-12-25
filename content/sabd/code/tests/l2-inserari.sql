@/w/code/l2-inserari.sql
COLUMN text_tab FORMAT A24
SELECT cod_tab, text_tab FROM org_tab_pnu WHERE cod_tab IN (1, 70) ORDER BY 1;
