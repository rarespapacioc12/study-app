SET TERMOUT OFF
@/w/code/l7-addjob.sql
SET TERMOUT ON
SELECT COUNT(*) AS joburi_inainte FROM jobs2_pnu;
@/w/code/l7-deljob.sql
