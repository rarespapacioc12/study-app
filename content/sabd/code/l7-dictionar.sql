-- Lab 7, 4.1: subprogramele in dictionarul datelor; foloseste get_anual_pnu (3.3) si add_emp_pnu (3.4)
-- #region solutie
COLUMN object_name   FORMAT A22
COLUMN text          FORMAT A90
COLUMN argument_name FORMAT A14
COLUMN data_type     FORMAT A12
SELECT object_name, object_type, status
FROM   user_objects
WHERE  object_type IN ('PROCEDURE', 'FUNCTION')
ORDER  BY object_type, object_name;

SELECT line, text FROM user_source WHERE name = 'GET_ANUAL_PNU' ORDER BY line;

SELECT position, argument_name, data_type, in_out, defaulted
FROM   user_arguments WHERE object_name = 'ADD_EMP_PNU' ORDER BY position;
DESCRIBE add_emp_pnu

SELECT object_name, deterministic, authid
FROM   user_procedures
WHERE  object_type IN ('PROCEDURE', 'FUNCTION')
ORDER  BY object_name;
-- #endregion
