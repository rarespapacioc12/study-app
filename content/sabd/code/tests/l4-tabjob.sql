COLUMN type_name FORMAT A14
COLUMN coll_type FORMAT A14
COLUMN elem_type_name FORMAT A14
COLUMN column_name FORMAT A18
COLUMN data_type FORMAT A14
COLUMN typecode FORMAT A12
COLUMN table_name FORMAT A18
COLUMN parent_table_name FORMAT A18
COLUMN parent_table_column FORMAT A20
@/w/code/l4-tabjob.sql
SELECT type_name, coll_type, upper_bound, elem_type_name, precision FROM user_coll_types WHERE type_name = 'LIST_ANG_PNU';
SELECT column_name, data_type FROM user_tab_columns WHERE table_name = 'JOB_EMP_PNU' ORDER BY column_id;
