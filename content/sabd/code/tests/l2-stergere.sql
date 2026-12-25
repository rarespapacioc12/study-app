COLUMN message FORMAT A190
SET ERRORLOGGING ON
INSERT INTO dep_pnu VALUES (280, 'Cercetare', NULL, NULL);
DEFINE p_cod = 280
@/w/code/l2-stergere.sql
DEFINE p_cod = 999
@/w/code/l2-stergere.sql
DEFINE p_cod = 50
SET TERMOUT OFF
@/w/code/l2-stergere.sql
SET TERMOUT ON
SELECT SUBSTR(REPLACE(message, USER || '.'), 1, 90) AS message FROM sperrorlog;
ROLLBACK;
