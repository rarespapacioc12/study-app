DEFINE p_loc = 1700
@/w/code/l5-oras.sql
PROMPT Cea mai mare lungime pe fiecare locatie:
SELECT d.location_id, MAX(LENGTH(d.department_name || ' ' || l.city)) AS lungime FROM dep_pnu d JOIN loc_pnu l ON l.location_id = d.location_id GROUP BY d.location_id ORDER BY 1;
PROMPT Un nume mai lung, la locatia 1500:
UPDATE dep_pnu SET department_name = 'Shipping Europe' WHERE department_id = 50;
DEFINE p_loc = 1500
@/w/code/l5-oras.sql
