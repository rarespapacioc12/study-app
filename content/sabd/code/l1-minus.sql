-- #region solutie
-- varianta 1: diferențele în ambele sensuri sunt vide
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  e.employee_id <> 200
AND    NOT EXISTS (SELECT project_id FROM works_on WHERE employee_id = 200
                   MINUS
                   SELECT project_id FROM works_on WHERE employee_id = e.employee_id)
AND    NOT EXISTS (SELECT project_id FROM works_on WHERE employee_id = e.employee_id
                   MINUS
                   SELECT project_id FROM works_on WHERE employee_id = 200);

-- varianta 2: "cel puțin aceleași" INTERSECT "cel mult aceleași"
(SELECT employee_id FROM works_on                     -- au toate proiectele lui 200
 WHERE  project_id IN (SELECT project_id FROM works_on WHERE employee_id = 200)
 GROUP  BY employee_id
 HAVING COUNT(*) = (SELECT COUNT(*) FROM works_on WHERE employee_id = 200)
 INTERSECT
 (SELECT employee_id FROM works_on                    -- nu au niciun proiect în plus
  MINUS
  SELECT employee_id FROM works_on
  WHERE  project_id NOT IN (SELECT project_id FROM works_on WHERE employee_id = 200)))
MINUS
SELECT 200 FROM dual;
-- #endregion
