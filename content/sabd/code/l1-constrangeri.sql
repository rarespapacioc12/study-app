COLUMN conditie FORMAT A28
COLUMN r_constraint_name FORMAT A18
COLUMN trimite_la FORMAT A12
-- #region solutie
SELECT c.constraint_name, c.constraint_type AS tip, c.search_condition_vc AS conditie,
       c.r_constraint_name, r.table_name AS trimite_la
FROM   user_constraints c
       LEFT JOIN user_constraints r ON r.constraint_name = c.r_constraint_name
WHERE  c.table_name = 'EMP_PNU'       -- numele se păstrează cu majuscule
ORDER  BY c.constraint_type, conditie, c.constraint_name;
-- #endregion
