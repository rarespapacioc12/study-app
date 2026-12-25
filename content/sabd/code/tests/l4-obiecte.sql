COLUMN type_name FORMAT A14
COLUMN coll_type FORMAT A14
COLUMN elem_type_name FORMAT A14
COLUMN column_name FORMAT A18
COLUMN data_type FORMAT A14
COLUMN typecode FORMAT A12
COLUMN table_name FORMAT A18
COLUMN parent_table_name FORMAT A18
COLUMN parent_table_column FORMAT A20
@/w/code/l4-obiecte.sql
SELECT type_name, typecode FROM user_types WHERE type_name IN ('ANG_JOB_PNU', 'INFO_PNU') ORDER BY 1;
SELECT table_name, parent_table_name, parent_table_column FROM user_nested_tables WHERE parent_table_name = 'DEP_PNU';
