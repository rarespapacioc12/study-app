@/w/code/l4-tipvector.sql
INSERT INTO test_pnu VALUES (100, proiect_pnu('Alfa', 'Beta', 'Gama', 'Delta', 'Epsilon'));
@/w/code/l4-atomic.sql
PROMPT DML pe un element al vectorului, prin TABLE:
UPDATE TABLE(SELECT proiecte_alocate FROM test_pnu WHERE cod_ang = 100) SET COLUMN_VALUE = 'X';
